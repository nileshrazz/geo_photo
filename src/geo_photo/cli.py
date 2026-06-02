"""Command-line interface."""

import click
from pathlib import Path
import logging
from geo_photo.core import MediaScanner, ExifExtractor, Organizer

logger = logging.getLogger(__name__)


@click.group()
def cli():
    """Geo-Photo: Organize media by geolocation."""
    pass


@cli.command()
@click.option(
    "--source",
    "-s",
    type=click.Path(exists=True),
    required=True,
    help="Source folder with media files"
)
def scan(source: str):
    """Scan folder for media files and show geolocation data."""
    source_path = Path(source)
    scanner = MediaScanner(source_path)
    items = scanner.scan(extensions={'.jpg', '.jpeg'})
    
    extractor = ExifExtractor()
    
    click.echo(f"\nFound {len(items)} JPG files:\n")
    click.echo(f"{'Filename':<40} {'GPS':<22} {'Date':<20}")
    click.echo("-" * 84)
    
    for item in items:
        lat, lon = extractor.extract_gps(item.path)
        item.latitude = lat
        item.longitude = lon
        item.date_taken = extractor.extract_date(item.path)
        
        gps_str = f"{lat:.4f}, {lon:.4f}" if lat and lon else "N/A"
        date_str = item.date_taken.strftime("%Y-%m-%d") if item.date_taken else "Unknown"
        
        click.echo(
            f"{item.filename:<40} {gps_str:<22} {date_str:<20}"
        )


@cli.command()
@click.option(
    "--source",
    "-s",
    type=click.Path(exists=True),
    required=True,
    help="Source folder"
)
@click.option(
    "--dest",
    "-d",
    type=click.Path(exists=False),
    required=True,
    help="Destination folder"
)
@click.option(
    "--copy/--move",
    default=True,
    help="Copy files (default) or move"
)
@click.option(
    "--dry-run",
    is_flag=True,
    help="Preview changes without moving files"
)
def organize(source: str, dest: str, copy: bool, dry_run: bool):
    """Organize media files by geolocation."""
    source_path = Path(source)
    dest_path = Path(dest)
    
    if not dest_path.exists():
        dest_path.mkdir(parents=True)
    
    click.echo("Scanning JPG files...")
    scanner = MediaScanner(source_path)
    items = scanner.scan(extensions={'.jpg', '.jpeg'})
    
    click.echo("Extracting GPS metadata...")
    extractor = ExifExtractor()
    for item in items:
        lat, lon = extractor.extract_gps(item.path)
        item.latitude = lat
        item.longitude = lon
        item.date_taken = extractor.extract_date(item.path)
    
    click.echo("Organizing files...")
    organizer = Organizer(dest_path)
    
    with click.progressbar(length=len(items),
                          label="Progress") as bar:
        def progress_cb(current, total):
            bar.update(1)
        
        stats = organizer.organize(
            items,
            copy=copy,
            dry_run=dry_run,
            progress_callback=progress_cb
        )
    
    click.echo("\n" + "="*50)
    click.echo(f"Total files: {stats['total']}")
    click.echo(f"Success: {stats['success']}")
    click.echo(f"Failed: {stats['failed']}")
    click.echo(f"Skipped: {stats['skipped']}")
    
    if stats['errors']:
        click.echo("\nErrors:")
        for error in stats['errors']:
            click.echo(f"  - {error}")


if __name__ == "__main__":
    cli()
