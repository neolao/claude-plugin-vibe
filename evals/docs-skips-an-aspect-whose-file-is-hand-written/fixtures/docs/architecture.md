# Architecture

Notes from the maintainers, kept by hand since the first hack day.

widgetcli has two modules: `src/commands/` runs one command, `src/storage/` owns `widgets.json`.

We agreed in the March review that commands never touch the file directly.
