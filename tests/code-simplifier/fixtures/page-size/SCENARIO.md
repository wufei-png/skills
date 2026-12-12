# Page size

A missing value selects 20 items. Zero explicitly disables output. Negative values raise `ValueError("negative page size")`. Callers use that error to reject invalid settings.

The function in `page.py` is the entire change. The tests are existing project files. Run them with `python -m unittest`.
