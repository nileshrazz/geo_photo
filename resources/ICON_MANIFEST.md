# Geo Photo Icon Manifest

This manifest maps the UI icon roles to Material Symbols Rounded icon names and the resource file names you should save.

## File naming convention
- Save icons as `resources/icons/<filename>.svg`
- Use rounded Material Symbols from Google Fonts
- Example: `resources/icons/icon_search.svg`

## Icon mapping

### Top toolbar
- `resources/icons/icon_import.svg` -> `upload_file` or `file_upload`
- `resources/icons/icon_map.svg` -> `map`
- `resources/icons/icon_gallery.svg` -> `photo_library`
- `resources/icons/icon_filter.svg` -> `filter_alt`
- `resources/icons/icon_export.svg` -> `download`
- `resources/icons/icon_view_dropdown.svg` -> `arrow_drop_down`

### Left sidebar
- `resources/icons/icon_search.svg` -> `search`
- `resources/icons/icon_rating_star.svg` -> `star`
- `resources/icons/icon_rating_star_border.svg` -> `star_border`
- `resources/icons/icon_keyword.svg` -> `keyword`
- `resources/icons/icon_date_range.svg` -> `date_range`
- `resources/icons/icon_camera.svg` -> `camera_alt`
- `resources/icons/icon_folder.svg` -> `folder`
- `resources/icons/icon_location_pin.svg` -> `place`
- `resources/icons/icon_add.svg` -> `add`
- `resources/icons/icon_expand.svg` -> `expand_more`
- `resources/icons/icon_collapse.svg` -> `expand_less`

### Center/map area
- `resources/icons/icon_map_marker.svg` -> `place`
- `resources/icons/icon_cluster.svg` -> `layers`
- `resources/icons/icon_region.svg` -> `map`
- `resources/icons/icon_zoom_in.svg` -> `zoom_in`
- `resources/icons/icon_zoom_out.svg` -> `zoom_out`
- `resources/icons/icon_map_layers.svg` -> `layers`
- `resources/icons/icon_photo_pin.svg` -> `photo`

### Bottom filmstrip
- `resources/icons/icon_thumbnail_frame.svg` -> `photo_library`
- `resources/icons/icon_selected.svg` -> `check_circle`
- `resources/icons/icon_rating_small.svg` -> `star_rate`
- `resources/icons/icon_chevron_left.svg` -> `chevron_left`
- `resources/icons/icon_chevron_right.svg` -> `chevron_right`

### Right metadata editor
- `resources/icons/icon_photo_preview.svg` -> `image`
- `resources/icons/icon_histogram.svg` -> `bar_chart` or `show_chart`
- `resources/icons/icon_gps.svg` -> `gps_fixed`
- `resources/icons/icon_gpx.svg` -> `route`
- `resources/icons/icon_match.svg` -> `check_circle`
- `resources/icons/icon_info.svg` -> `info`
- `resources/icons/icon_save.svg` -> `save`
- `resources/icons/icon_text_field.svg` -> `text_fields`
- `resources/icons/icon_dropdown.svg` -> `arrow_drop_down`
- `resources/icons/icon_keyword_tag.svg` -> `label`

### Optional polish icons
- `resources/icons/icon_settings.svg` -> `settings`
- `resources/icons/icon_help.svg` -> `help`
- `resources/icons/icon_refresh.svg` -> `refresh`
- `resources/icons/icon_clear.svg` -> `cancel`
- `resources/icons/icon_map_check.svg` -> `task_alt`
- `resources/icons/icon_eye.svg` -> `visibility`

## Usage notes
- This set is designed to match the screenshot and provide rounded Material style.
- If an exact Material Symbols name is not available or you want a better fit, use the nearest related icon from Google Fonts icons.
- Keep all icons as SVG for crisp scaling in the PyQt5 UI.
