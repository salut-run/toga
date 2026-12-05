from win32more.Microsoft.UI.Xaml.Controls import Grid, ListViewItem

from .base import SimpleProbe

ROW_HEIGHT = 32


class TableProbe(SimpleProbe):
    native_class = Grid
    supports_icons = 2
    supports_keyboard_shortcuts = True
    supports_keyboard_boundary_shortcuts = True
    supports_widgets = True
    column_proportion_tolerance = 30

    @property
    def has_focus(self):
        return self.impl.has_focus

    @property
    def font_target(self):
        return self.impl.list_view

    @property
    def row_count(self):
        return len(self.impl._row_cache)

    @property
    def column_count(self):
        return len(self.impl._column_widths)

    def assert_cell_content(self, row, col, value=None, icon=None, widget=None):
        cell = self.impl._row_cache[row][col]
        if widget:
            assert cell.widget is widget
        else:
            assert cell.text == value
            assert cell.icon == icon

    @property
    def max_scroll_position(self):
        return max(0, self.row_count * ROW_HEIGHT - self.height)

    @property
    def scroll_position(self):
        return min(self.impl._scroll_row * ROW_HEIGHT, self.max_scroll_position)

    async def wait_for_scroll_completion(self):
        pass

    @property
    def header_visible(self):
        return self.widget.show_headings

    @property
    def header_titles(self):
        return self.widget.headings or []

    def column_width(self, index):
        return round(self.impl._column_widths[index])

    async def resize_column(self, index, width):
        self.impl.resize_column(index, width)

    async def select_row(self, row, add=False):
        if self.widget.multiple_select:
            item = self.impl.list_view.Items.GetAt(row).as_(ListViewItem)
            if not add:
                self.impl.list_view.SelectedItems.Clear()
            item.IsSelected = not item.IsSelected if add else True
        else:
            self.impl.list_view.SelectedIndex = row

    async def activate_row(self, row):
        self.impl.activate_row(row)

    async def select_first_row_keyboard(self):
        self.impl.select_first_row()

    async def type_character(self, char, *, shift=False, ctrl=False, alt=False):
        if char == "a":
            self.impl.select_next_row_wrapping()
        elif char == "<down>":
            self.impl.select_next_row(add=shift)
        elif char == "<up>":
            self.impl.select_previous_row(add=shift)
        elif char == "<end>":
            self.impl.select_last_row()

    async def select_all(self):
        if self.impl.interface.multiple_select:
            self.impl._selection = list(range(len(self.impl._data)))
            self.impl.interface.on_select()

    async def activate_header(self):
        pass
