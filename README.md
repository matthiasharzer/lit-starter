# lit-starter

A small project starter for developing web UIs using Lit Components and TypeScript

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
<br>

## Todos after cloning

- [ ] Change component prefix from `ls-...` to your own
  - `src/App.ts`
  - `src/views/*/view.ts`
  - `src/components/Background.ts`
  - `src/components/ViewLayout.ts`
  - `public/index.html`
- [ ] Change the HTML-title
  - `public/index.html`
- [ ] Adjust theming
  - `public/index.css`
  - `src/components/Background.ts`
- [ ] Change the package name in `package.json`
- [ ] Delete unused files
  - `ui.go` if not using within a Go-project
  - `.github/` if is not repository root
  - `.gitignore`
  - `Makefile`
	- `init.py`

## Quickstart via `init.py`

 The `init.py` script is a fast way to download the lit-starter and configures some essential settings, like adjusting the component prefix, chaning the package name / html title, deleting unneeded files etc.

 ### Windows
 ```powershell
 curl -sSL https://raw.githubusercontent.com/matthiasharzer/lit-starter/refs/heads/main/init.py | python -
 ```

 ### Linux
 ```sh
 python3 <(curl -sSL https://raw.githubusercontent.com/matthiasharzer/lit-starter/refs/heads/main/init.py)
 ```

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details
