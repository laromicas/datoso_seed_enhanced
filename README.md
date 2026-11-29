![Datoso](https://github.com/laromicas/datoso/blob/master/bearlogo.png?raw=true)

# Datoso Seed Enhanced ROMs

[Datoso](https://github.com/laromicas/datoso) is a Python command line tool that downloads DAT files and organizes
them into a [ROMVault](https://www.romvault.com/)-compatible DatRoot.
This seed adds the Enhanced ROMs Collection: enhanced versions and hacks of Sega and Super Famicom games.

## What it fetches

The DATs of the [Enhanced ROMs Collection (2025)](https://archive.org/details/Enhanced-ROMs-2025) on Internet Archive,
based on ChadMaster's enhanced archives:

- 32X MD+ and MSU-MD
- Sega CD hacks
- Mega Drive Enhanced Colors, MD+, Mode 1 CD and MSU-MD
- Super Famicom Enhanced Colors, Speed Hacks and MSU-SFC (MSU1)

Downloads go through [datoso-plugin-internetarchive](https://github.com/laromicas/datoso_plugin_internetarchive),
installed as a dependency. This seed replaces the retired `datoso_seed_sfc_*` seeds.

## Installation

Requires Python 3.11+. Use pip (a virtual environment is recommended):

```bash
pip install datoso-seed-enhanced
pip install "datoso[enhanced]"   # same, through datoso's extras
```

## Usage

```bash
datoso enhanced --fetch --process     # or -f -p
datoso enhanced -f -p --use-internal  # datoso's downloader instead of the internetarchive library
datoso enhanced -h                    # every option
```

Options apply to that run; make one permanent with e.g.
`datoso config --set INTERNET_ARCHIVE.IADownloadUtility False`.
See [Datoso](https://github.com/laromicas/datoso) for configuration and the other commands.

## TODO

- Tests

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.
Please make sure to update tests as appropriate.

## License

[MIT](https://choosealicense.com/licenses/mit/)
