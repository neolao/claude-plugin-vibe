# widgetcli

A tiny CLI to manage widgets from the command line.

## Features

<!-- vibe:begin:features -->
TODO: fill in features once the project stabilizes.
<!-- vibe:end:features -->

## About this project

Widgetcli started as a personal weekend project to learn how to package small CLI tools; this paragraph is maintained entirely by hand and must never be rewritten by any tooling, no matter what else changes in this file.

## Installation

<!-- vibe:begin:install -->
Requires Node.js. From a checkout of this repository:

```sh
npm install -g .
```

Check it with `widgetcli list`. Remove it with `npm uninstall -g widgetcli`.
<!-- vibe:end:install -->

## Usage

<!-- vibe:begin:usage -->
Add a widget:

```sh
widgetcli add gear
```

List your widgets, one per line, or as CSV:

```sh
widgetcli list
widgetcli list --csv
```

Remove a widget you no longer need:

```sh
widgetcli remove gear
```
<!-- vibe:end:usage -->
