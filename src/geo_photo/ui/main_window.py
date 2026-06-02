"""Main PyQt5 application window."""

import logging
import os
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Optional
from datetime import datetime
import shutil
from PIL import Image
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QLineEdit, QFileDialog, QProgressBar,
    QTableWidget, QTableWidgetItem, QListWidget, QListWidgetItem,
    QAbstractItemView, QCheckBox, QMessageBox, QComboBox, QMenu,
    QDialog, QTextEdit, QInputDialog, QGridLayout
)
from PyQt5.QtCore import QSize, Qt, pyqtSignal, QPoint, QTimer
from PyQt5.QtGui import QIcon, QPixmap

from geo_photo.core import MediaScanner, ExifExtractor, Geocoder, Organizer
from .worker import WorkerThread
from .theme import apply_theme

logger = logging.getLogger(__name__)


class MainWindow(QMainWindow):
    """Main application window with simple JPG metadata organization."""

    log_message = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Geo-Photo Organizer")
        self.setGeometry(100, 100, 1100, 620)

        self.source_folder: Optional[Path] = None
        self.dest_folder: Optional[Path] = None
        self.media_items: list = []
        self.worker_thread: Optional[WorkerThread] = None
        self.geocode_thread: Optional[WorkerThread] = None
        self.rotate_thread: Optional[WorkerThread] = None
        self.rotate_errors: list = []
        self._populate_table_index = 0
        self._populate_grid_index = 0

        self._init_ui()

    def _init_ui(self):
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout(main_widget)
        main_layout.setContentsMargins(12, 12, 12, 12)
        main_layout.setSpacing(10)

        folder_layout = QHBoxLayout()
        folder_layout.addWidget(QLabel("Source Folder:"))
        self.source_input = QLineEdit()
        self.source_input.setReadOnly(True)
        folder_layout.addWidget(self.source_input)
        browse_source_button = QPushButton("Browse Source")
        browse_source_button.clicked.connect(self._browse_source)
        folder_layout.addWidget(browse_source_button)

        folder_layout.addSpacing(16)
        folder_layout.addWidget(QLabel("Destination Folder:"))
        self.dest_input = QLineEdit()
        self.dest_input.setReadOnly(True)
        folder_layout.addWidget(self.dest_input)
        browse_dest_button = QPushButton("Browse Destination")
        browse_dest_button.clicked.connect(self._browse_dest)
        folder_layout.addWidget(browse_dest_button)
        main_layout.addLayout(folder_layout)

        action_layout = QHBoxLayout()
        self.scan_button = QPushButton("Scan JPGs")
        self.scan_button.clicked.connect(self._on_scan)
        action_layout.addWidget(self.scan_button)

        self.stop_button = QPushButton("Stop Scan")
        self.stop_button.clicked.connect(self._on_stop_scan)
        self.stop_button.setEnabled(False)
        action_layout.addWidget(self.stop_button)

        self.organize_button = QPushButton("Organize Files")
        self.organize_button.clicked.connect(self._on_organize)
        self.organize_button.setEnabled(False)
        action_layout.addWidget(self.organize_button)

        self.view_combo = QComboBox()
        self.view_combo.addItems(["List", "Grid"])
        self.view_combo.currentTextChanged.connect(self._on_view_changed)
        action_layout.addWidget(QLabel("View:"))
        action_layout.addWidget(self.view_combo)

        # Dark mode toggle
        self.dark_mode_check = QCheckBox("Dark Mode")
        self.dark_mode_check.setChecked(True)
        self.dark_mode_check.toggled.connect(self._on_dark_mode_toggled)
        action_layout.addWidget(self.dark_mode_check)

        self.dry_run_check = QCheckBox("Dry Run")
        self.dry_run_check.setChecked(True)
        action_layout.addWidget(self.dry_run_check)

        self.copy_check = QCheckBox("Copy Files")
        self.copy_check.setChecked(True)
        action_layout.addWidget(self.copy_check)

        action_layout.addStretch()
        main_layout.addLayout(action_layout)

        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        main_layout.addWidget(self.progress_bar)

        self.status_label = QLabel("Select a source and destination folder.")
        main_layout.addWidget(self.status_label)

        self.media_table = QTableWidget()
        self.media_table.setColumnCount(8)
        self.media_table.setHorizontalHeaderLabels([
            "Preview", "Filename", "Location", "Latitude",
            "Longitude", "Date", "Folder", "Status"
        ])
        self.media_table.setColumnWidth(0, 140)
        self.media_table.setColumnWidth(1, 250)
        self.media_table.setColumnWidth(2, 180)
        self.media_table.setColumnWidth(3, 100)
        self.media_table.setColumnWidth(4, 100)
        self.media_table.setColumnWidth(5, 100)
        self.media_table.setColumnWidth(6, 250)
        self.media_table.setColumnWidth(7, 120)
        self.media_table.setIconSize(QSize(120, 120))
        self.media_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.media_table.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.media_table.setContextMenuPolicy(Qt.CustomContextMenu)
        self.media_table.customContextMenuRequested.connect(self._on_table_context_menu)
        self.media_table.itemDoubleClicked.connect(self._on_table_item_double_clicked)
        main_layout.addWidget(self.media_table)

        self.grid_view = QListWidget()
        self.grid_view.setContextMenuPolicy(Qt.CustomContextMenu)
        self.grid_view.customContextMenuRequested.connect(self._on_grid_context_menu)
        self.grid_view.setViewMode(QListWidget.IconMode)
        self.grid_view.setResizeMode(QListWidget.Adjust)
        self.grid_view.setMovement(QListWidget.Static)
        self.grid_view.setWrapping(True)
        self.grid_view.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.grid_view.setIconSize(QSize(160, 120))
        self.grid_view.setSpacing(12)
        self.grid_view.itemDoubleClicked.connect(self._on_grid_item_double_clicked)
        self.grid_view.setVisible(False)
        main_layout.addWidget(self.grid_view)

        apply_theme(self, dark=self.dark_mode_check.isChecked())
        self._setup_log_handler()

    def _browse_source(self):
        folder = QFileDialog.getExistingDirectory(self, "Select Source Folder")
        if folder:
            self.source_folder = Path(folder)
            self.source_input.setText(str(self.source_folder))
            self.status_label.setText("Source folder selected.")
            self.organize_button.setEnabled(False)

    def _on_dark_mode_toggled(self, checked: bool):
        apply_theme(self, dark=checked)

    def _browse_dest(self):
        folder = QFileDialog.getExistingDirectory(self, "Select Destination Folder")
        if folder:
            self.dest_folder = Path(folder)
            self.dest_input.setText(str(self.dest_folder))
            self.status_label.setText("Destination folder selected.")
            self.organize_button.setEnabled(bool(self.media_items) and self.dest_folder is not None)

    def _on_scan(self):
        if not self.source_folder or not self.source_folder.exists():
            QMessageBox.warning(self, "Error", "Please select a valid source folder.")
            return

        self.scan_button.setEnabled(False)
        self.stop_button.setEnabled(True)
        self.organize_button.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.status_label.setText("Scanning JPG files...")

        self.worker_thread = WorkerThread(self._scan_worker)
        self.worker_thread.finished.connect(self._on_scan_finished)
        self.worker_thread.progress.connect(self._update_progress)
        self.worker_thread.error.connect(self._on_worker_error)
        self.worker_thread.start()

    def _on_stop_scan(self):
        if self.worker_thread:
            self.worker_thread.stop()
            self.status_label.setText("Stopping scan... please wait.")
            self.stop_button.setEnabled(False)

    def _scan_worker(self, progress_callback=None, stop_callback=None):
        scanner = MediaScanner(self.source_folder)
        self.media_items = scanner.scan(extensions={'.jpg', '.jpeg'})

        if not self.media_items:
            return

        # Use a fixed number of threads for scanning to limit resource usage
        thread_count = 5

        executor = ThreadPoolExecutor(max_workers=thread_count)
        extractor = ExifExtractor()

        futures = [executor.submit(self._populate_media_item, item, stop_callback, extractor) for item in self.media_items]

        completed = 0
        try:
            for future in as_completed(futures):
                if stop_callback is not None and not stop_callback():
                    break
                future.result()
                completed += 1
                if progress_callback:
                    progress_callback(completed, len(self.media_items))
        finally:
            executor.shutdown(wait=True)

    def _populate_media_item(self, item, stop_callback=None, extractor: Optional[object] = None):
        if stop_callback is not None and not stop_callback():
            return item

        if extractor is None:
            extractor = ExifExtractor()

        lat, lon = extractor.extract_gps(item.path)
        item.latitude = lat
        item.longitude = lon
        item.date_taken = extractor.extract_date(item.path)
        item.country = None
        item.city = None

        metadata = extractor.extract_image_info(item.path)
        item.width = metadata.get("width")
        item.height = metadata.get("height")
        item.camera_make = metadata.get("camera_make")
        item.camera_model = metadata.get("camera_model")
        item.f_stop = metadata.get("f_stop")
        item.exposure_time = metadata.get("exposure_time")
        item.iso_speed = metadata.get("iso_speed")

        return item

    def _on_scan_finished(self):
        self.scan_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.progress_bar.setVisible(False)
        self.status_label.setText(f"Scan complete: {len(self.media_items)} JPG files found.")
        self._populate_media_table()
        self._populate_grid_view()
        self.organize_button.setEnabled(bool(self.media_items) and self.dest_folder is not None)
        QMessageBox.information(self, "Scan Complete", f"Found {len(self.media_items)} JPG files.")
        self._start_geocoding()

    def _start_geocoding(self):
        if self.geocode_thread and self.geocode_thread.isRunning():
            return

        items_to_geocode = [item for item in self.media_items if item.latitude is not None and item.longitude is not None]
        if not items_to_geocode:
            return

        self.status_label.setText("Resolving location names in background...")
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.progress_bar.setMaximum(len(items_to_geocode))

        self.geocode_thread = WorkerThread(self._geocode_worker, args=(items_to_geocode,))
        self.geocode_thread.progress.connect(self._update_progress)
        self.geocode_thread.finished.connect(self._on_geocode_finished)
        self.geocode_thread.error.connect(self._on_worker_error)
        self.geocode_thread.start()

    def _geocode_worker(self, items, progress_callback=None, stop_callback=None):
        geocoder = Geocoder()
        for idx, item in enumerate(items):
            if stop_callback is not None and not stop_callback():
                break
            country, city = geocoder.reverse_geocode(item.latitude, item.longitude)
            item.country = country
            item.city = city
            if progress_callback:
                progress_callback(idx + 1, len(items))

    def _on_geocode_finished(self):
        self.progress_bar.setVisible(False)
        self.status_label.setText(f"Location names updated for scanned images.")
        self._populate_media_table()
        self._populate_grid_view()

    def _on_organize(self):
        if not self.dest_folder or not self.dest_folder.exists():
            QMessageBox.warning(self, "Error", "Please select a valid destination folder.")
            return

        if not self.media_items:
            QMessageBox.warning(self, "Error", "No JPG files to organize.")
            return

        self.organize_button.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.status_label.setText("Organizing files...")

        copy_mode = self.copy_check.isChecked()
        dry_run = self.dry_run_check.isChecked()

        self.worker_thread = WorkerThread(self._organize_worker, args=(copy_mode, dry_run))
        self.worker_thread.finished.connect(self._on_organize_finished)
        self.worker_thread.progress.connect(self._update_progress)
        self.worker_thread.error.connect(self._on_worker_error)
        self.worker_thread.start()

    def _organize_worker(self, copy_mode: bool, dry_run: bool, progress_callback=None, stop_callback=None):
        organizer = Organizer(self.dest_folder)
        organizer.organize(
            self.media_items,
            copy=copy_mode,
            dry_run=dry_run,
            progress_callback=progress_callback,
        )

    def _on_organize_finished(self):
        self.organize_button.setEnabled(True)
        self.progress_bar.setVisible(False)
        self.status_label.setText("Organization complete.")
        msg = "Organization complete!"
        if self.dry_run_check.isChecked():
            msg += " (Dry run - no files were moved.)"
        QMessageBox.information(self, "Done", msg)

    def _populate_media_table(self):
        self._populate_table_index = 0
        self.media_table.setRowCount(len(self.media_items))
        self.media_table.setUpdatesEnabled(False)
        self._populate_media_table_chunk()

    def _populate_media_table_chunk(self, chunk_size: int = 8):
        end = min(self._populate_table_index + chunk_size, len(self.media_items))
        for row in range(self._populate_table_index, end):
            item = self.media_items[row]
            preview_item = QTableWidgetItem()
            preview_item.setFlags(preview_item.flags() ^ Qt.ItemIsEditable)
            preview_item.setData(Qt.UserRole, item)
            try:
                pix = QPixmap(str(item.path))
                if not pix.isNull():
                    thumb = pix.scaled(120, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                    preview_item.setIcon(QIcon(thumb))
                else:
                    preview_item.setText("No preview")
            except Exception:
                preview_item.setText("No preview")
            self.media_table.setItem(row, 0, preview_item)

            self.media_table.setItem(row, 1, QTableWidgetItem(item.filename))
            location_str = f"{item.city or 'Unknown'}, {item.country or 'Unknown'}"
            self.media_table.setItem(row, 2, QTableWidgetItem(location_str))
            lat_str = f"{item.latitude:.4f}" if item.latitude is not None else "N/A"
            lon_str = f"{item.longitude:.4f}" if item.longitude is not None else "N/A"
            date_str = item.date_taken.strftime("%Y-%m-%d") if item.date_taken else "Unknown"
            folder_str = item.get_folder_path()
            status_str = "Has GPS" if item.has_geotag() else "No GPS"

            self.media_table.setItem(row, 3, QTableWidgetItem(lat_str))
            self.media_table.setItem(row, 4, QTableWidgetItem(lon_str))
            self.media_table.setItem(row, 5, QTableWidgetItem(date_str))
            self.media_table.setItem(row, 6, QTableWidgetItem(folder_str))
            self.media_table.setItem(row, 7, QTableWidgetItem(status_str))
            self.media_table.setRowHeight(row, 130)

        self._populate_table_index = end
        if self._populate_table_index < len(self.media_items):
            QTimer.singleShot(0, self._populate_media_table_chunk)
        else:
            self.media_table.setUpdatesEnabled(True)

    def _populate_grid_view(self):
        self._populate_grid_index = 0
        self.grid_view.clear()
        self.grid_view.setUpdatesEnabled(False)
        self._populate_grid_view_chunk()

    def _populate_grid_view_chunk(self, chunk_size: int = 6):
        end = min(self._populate_grid_index + chunk_size, len(self.media_items))
        for idx in range(self._populate_grid_index, end):
            item = self.media_items[idx]
            list_item = QListWidgetItem()
            try:
                pix = QPixmap(str(item.path))
                if not pix.isNull():
                    thumb = pix.scaled(160, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                    list_item.setIcon(QIcon(thumb))
            except Exception:
                pass

            list_item.setData(Qt.UserRole, item)
            location_str = f"{item.city or 'Unknown'}, {item.country or 'Unknown'}"
            date_str = item.date_taken.strftime("%Y-%m-%d") if item.date_taken else "Unknown"
            folder_str = item.get_folder_path()
            status_str = "Has GPS" if item.has_geotag() else "No GPS"

            list_item.setText(
                f"{item.filename}\n{location_str}\n{date_str}\n{folder_str}\n{status_str}"
            )
            list_item.setSizeHint(QSize(220, 180))
            self.grid_view.addItem(list_item)

        self._populate_grid_index = end
        if self._populate_grid_index < len(self.media_items):
            QTimer.singleShot(0, self._populate_grid_view_chunk)
        else:
            self.grid_view.setUpdatesEnabled(True)

    def _get_selected_table_items(self, clicked_item):
        selection = self.media_table.selectionModel().selectedRows()
        selected_rows = {index.row() for index in selection}
        clicked_row = None
        for row in range(self.media_table.rowCount()):
            item = self.media_table.item(row, 0)
            if item and item.data(Qt.UserRole) is clicked_item:
                clicked_row = row
                break

        if clicked_row is None:
            return [clicked_item]

        if clicked_row not in selected_rows:
            self.media_table.clearSelection()
            self.media_table.selectRow(clicked_row)
            selected_rows = {clicked_row}

        selected_items = []
        for row in sorted(selected_rows):
            table_item = self.media_table.item(row, 0)
            if table_item:
                media_item = table_item.data(Qt.UserRole)
                if media_item:
                    selected_items.append(media_item)
        return selected_items or [clicked_item]

    def _get_selected_grid_items(self, clicked_item):
        selected_items = self.grid_view.selectedItems()
        if not selected_items or clicked_item not in [item.data(Qt.UserRole) for item in selected_items]:
            self.grid_view.clearSelection()
            for index in range(self.grid_view.count()):
                list_item = self.grid_view.item(index)
                if list_item and list_item.data(Qt.UserRole) is clicked_item:
                    list_item.setSelected(True)
                    return [clicked_item]
            return [clicked_item]

        return [item.data(Qt.UserRole) for item in selected_items if item.data(Qt.UserRole)]

    def _on_table_context_menu(self, pos):
        item = self.media_table.itemAt(pos)
        if not item:
            return
        row = item.row()
        media_item = self.media_table.item(row, 0).data(Qt.UserRole)
        if media_item is None:
            return
        selected_items = self._get_selected_table_items(media_item)
        self._show_item_context_menu(selected_items, self.media_table.viewport().mapToGlobal(pos))

    def _on_grid_context_menu(self, pos):
        list_item = self.grid_view.itemAt(pos)
        if not list_item:
            return
        media_item = list_item.data(Qt.UserRole)
        if media_item is None:
            return
        selected_items = self._get_selected_grid_items(media_item)
        self._show_item_context_menu(selected_items, self.grid_view.viewport().mapToGlobal(pos))

    def _on_table_item_double_clicked(self, table_item):
        if not table_item:
            return
        row = table_item.row()
        media_item = self.media_table.item(row, 0).data(Qt.UserRole)
        if media_item:
            self._show_details_dialog(media_item)

    def _on_grid_item_double_clicked(self, list_item):
        if not list_item:
            return
        media_item = list_item.data(Qt.UserRole)
        if media_item:
            self._show_details_dialog(media_item)

    def _show_item_context_menu(self, items, global_pos):
        menu = QMenu(self)
        menu.addAction("Copy to destination", lambda: self._copy_or_move_items(items, move=False))
        menu.addAction("Move to destination", lambda: self._copy_or_move_items(items, move=True))
        menu.addSeparator()
        menu.addAction("Rotate image", lambda: self._prompt_rotate_items(items))
        menu.addAction("Details", lambda: self._show_details_dialog(items[0]))
        menu.exec_(global_pos)

    def _copy_or_move_items(self, items, move: bool = False):
        if not self.dest_folder or not self.dest_folder.exists():
            QMessageBox.warning(self, "Error", "Please select a destination folder first.")
            return

        failed = []
        for item in items:
            try:
                dest_dir = self.dest_folder / item.get_folder_path()
                dest_dir.mkdir(parents=True, exist_ok=True)
                dest_path = dest_dir / item.filename
                dest_path = self._resolve_conflict_path(dest_path)
                if move:
                    shutil.move(str(item.path), str(dest_path))
                    item.path = dest_path
                else:
                    shutil.copy2(str(item.path), str(dest_path))
            except Exception as exc:
                failed.append((item.filename, str(exc)))

        self._populate_media_table()
        self._populate_grid_view()

        if failed:
            errors = "\n".join(f"{name}: {error}" for name, error in failed)
            QMessageBox.warning(
                self,
                "Partial Failure",
                f"Some files could not be {'moved' if move else 'copied'}:\n{errors}"
            )
        else:
            action_name = "Moved" if move else "Copied"
            QMessageBox.information(self, "Success", f"{action_name} {len(items)} file(s).")

    def _copy_or_move_item(self, item, move: bool = False):
        self._copy_or_move_items([item], move=move)

    def _prompt_rotate_items(self, items):
        if self.rotate_thread and self.rotate_thread.isRunning():
            QMessageBox.warning(self, "Rotation in progress", "Please wait for the current rotation to finish.")
            return

        options = [
            "Clockwise 90",
            "Clockwise 180",
            "Clockwise 270",
            "Anticlockwise 90",
        ]
        choice, ok = QInputDialog.getItem(
            self,
            "Rotate Image",
            "Select rotation:",
            options,
            0,
            False,
        )
        if not ok or not choice:
            return

        angle_map = {
            "Clockwise 90": -90,
            "Clockwise 180": 180,
            "Clockwise 270": -270,
            "Anticlockwise 90": 90,
        }
        angle = angle_map.get(choice, 0)

        self.rotate_errors = []
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.progress_bar.setMaximum(max(len(items), 1))
        self.status_label.setText(f"Rotating {len(items)} image(s)...")
        self.media_table.setEnabled(False)
        self.grid_view.setEnabled(False)

        self.rotate_thread = WorkerThread(self._rotate_worker, args=(items, angle))
        self.rotate_thread.progress.connect(self._update_progress)
        self.rotate_thread.finished.connect(lambda: self._on_rotate_finished(choice, len(items)))
        self.rotate_thread.error.connect(self._on_worker_error)
        self.rotate_thread.start()

    def _rotate_worker(self, items, angle, progress_callback=None, stop_callback=None):
        failed = []
        for idx, item in enumerate(items):
            if stop_callback is not None and not stop_callback():
                break
            try:
                with Image.open(str(item.path)) as image:
                    exif = image.getexif()
                    if exif:
                        exif[274] = 1
                    rotated = image.rotate(angle, expand=True)
                    if exif:
                        rotated.save(str(item.path), exif=exif)
                    else:
                        rotated.save(str(item.path))
            except Exception as exc:
                failed.append((item.filename, str(exc)))
            if progress_callback:
                progress_callback(idx + 1, len(items))

        if failed:
            error_text = "\n".join(f"{name}: {error}" for name, error in failed)
            raise Exception(f"Some files could not be rotated:\n{error_text}")

    def _on_rotate_finished(self, choice, count):
        self.media_table.setEnabled(True)
        self.grid_view.setEnabled(True)
        self.progress_bar.setVisible(False)
        self.status_label.setText(f"Rotated {count} image(s).")
        self._populate_media_table()
        self._populate_grid_view()

    def _rotate_item(self, item):
        self._prompt_rotate_items([item])

    def _show_details_dialog(self, item):
        dialog = QDialog(self)
        dialog.setWindowTitle("Image Details")
        dialog.resize(700, 520)

        layout = QVBoxLayout(dialog)

        preview_label = QLabel()
        preview_label.setAlignment(Qt.AlignCenter)
        try:
            pix = QPixmap(str(item.path))
            if not pix.isNull():
                preview_label.setPixmap(pix.scaled(640, 360, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        except Exception:
            preview_label.setText("Preview unavailable")
        layout.addWidget(preview_label)

        dest_path = "N/A"
        if self.dest_folder is not None:
            dest_path = str(self.dest_folder / item.get_folder_path() / item.filename)

        created = "Unknown"
        try:
            stat = item.path.stat()
            created = datetime.fromtimestamp(stat.st_ctime).strftime("%Y-%m-%d %H:%M:%S")
        except Exception:
            pass

        details_layout = QGridLayout()
        details_layout.setHorizontalSpacing(16)
        details_layout.setVerticalSpacing(8)

        info_rows = [
            ("Type", f"{item.path.suffix.upper().strip('.')} File"),
            ("Size", f"{item.file_size / (1024 * 1024):.2f} MB"),
            ("File location", str(item.path)),
            ("Date modified", datetime.fromtimestamp(item.path.stat().st_mtime).strftime("%Y-%m-%d %H:%M %p")),
            ("Date taken", item.date_taken.strftime("%d/%m/%Y %I:%M %p") if item.date_taken else "Unknown"),
            ("Location", f"{item.city or 'Unknown'}, {item.country or 'Unknown'}"),
            ("Dimensions", f"{item.width} x {item.height}" if item.width and item.height else "Unknown"),
            ("Camera maker", item.camera_make or "Unknown"),
            ("Camera model", item.camera_model or "Unknown"),
            ("F-stop", item.f_stop or "Unknown"),
            ("Exposure time", item.exposure_time or "Unknown"),
            ("ISO speed", item.iso_speed or "Unknown"),
        ]

        for row, (label_text, value_text) in enumerate(info_rows):
            label = QLabel(label_text)
            label.setStyleSheet("font-weight: bold")
            value = QLabel(value_text)
            value.setTextInteractionFlags(Qt.TextSelectableByMouse)
            details_layout.addWidget(label, row, 0, Qt.AlignTop)
            details_layout.addWidget(value, row, 1, Qt.AlignTop)

        layout.addLayout(details_layout)

        close_button = QPushButton("Close")
        close_button.clicked.connect(dialog.close)
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(close_button)
        layout.addLayout(button_layout)

        dialog.exec_()

    def _resolve_conflict_path(self, path):
        if not path.exists():
            return path
        stem = path.stem
        suffix = path.suffix
        counter = 1
        while True:
            new_path = path.parent / f"{stem}_{counter}{suffix}"
            if not new_path.exists():
                return new_path
            counter += 1

    def _on_view_changed(self, view_type: str):
        is_grid = view_type == "Grid"
        self.media_table.setVisible(not is_grid)
        self.grid_view.setVisible(is_grid)

    def _update_progress(self, current: int, total: int):
        self.progress_bar.setMaximum(max(total, 1))
        self.progress_bar.setValue(current)
        self.progress_bar.setFormat(f"{current}/{total} files")

    def _on_worker_error(self, error_message: str):
        self.scan_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.organize_button.setEnabled(True)
        self.progress_bar.setVisible(False)
        self.status_label.setText("Error occurred.")
        QMessageBox.critical(self, "Error", error_message)

    def _setup_log_handler(self):
        self.log_message.connect(lambda msg: None)

        class NullHandler(logging.Handler):
            def emit(inner_self, record):
                pass

        handler = NullHandler()
        logging.getLogger().addHandler(handler)
