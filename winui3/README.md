# toga-winui3

<!-- rumdl-disable MD013 -->
[![Python Versions](https://img.shields.io/pypi/pyversions/toga-winui3.svg)](https://pypi.python.org/pypi/toga-winui3)
[![BSD-3-Clause License](https://img.shields.io/pypi/l/toga-winui3.svg)](https://github.com/beeware/toga/blob/main/winui3/LICENSE)
[![Project status](https://img.shields.io/pypi/status/toga-winui3.svg)](https://pypi.python.org/pypi/toga-winui3)
<!-- rumdl-enable MD013 -->

An experimental Windows backend for the [Toga widget toolkit](https://beeware.org/toga) using the WinUI 3 API from the Windows App SDK.

This package isn't much use by itself; it needs to be combined with [the core Toga library](https://pypi.python.org/pypi/toga-core).

This backend is not the default Windows backend. To use it in a development checkout, install `toga-core`, `travertino`, and `toga-winui3`, then set `TOGA_BACKEND=toga_winui3` before starting the app.

For platform requirements, see the [Windows platform documentation](https://toga.beeware.org/en/latest/reference/platforms/windows#experimental-winui-3-backend).

For more details, see [Toga's documentation](https://toga.beeware.org), or the [Toga project on GitHub](https://github.com/beeware/toga).

## Community

Toga is part of the [BeeWare suite](https://beeware.org). You can talk to the community through:

- [@beeware@fosstodon.org on Mastodon](https://fosstodon.org/@beeware)
- [Discord](https://beeware.org/bee/chat/)
- The Toga [GitHub Discussions forum](https://github.com/beeware/toga/discussions)

We foster a welcoming and respectful community as described in our [BeeWare Community Code of Conduct](https://beeware.org/community/behavior/).

## Contributing

If you experience problems with Toga, [log them on GitHub](https://github.com/beeware/toga/issues).

If you'd like to contribute to Toga development, our [contribution guide](https://toga.beeware.org/en/latest/how-to/contribute/) details how to set up a development environment, and other requirements we have as part of our contribution process.

## Building the development wheels

With Git, Python 3.11.4 or newer and uv installed, run the following command from the repository root. It builds matching Toga Core, Dummy and Travertino wheels and one WinUI wheel for each Windows architecture. Each WinUI wheel includes the WebView2 loader for its architecture.

```console
python winui3/build_wheels.py --revision HEAD --output dist
```

The version includes the first nine characters of the resolved commit. The builder uses the commit timestamp for archive entries and prints the SHA-256 digest of each wheel.
