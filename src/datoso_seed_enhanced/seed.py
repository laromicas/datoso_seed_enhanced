"""The 2.0 definition of the seed (datoso 2 uses it from phase 8 of the overhaul; until then the 1.x modules)."""
from datoso.seed import DatInfo, FetchContext, NameContext, NameParts, SeedDefinition, Source, last_group, split_name
from datoso_fetch_internetarchive import fetch_item

from datoso_seed_enhanced import __description__, __version__


def name(dat: DatInfo, _ctx: NameContext) -> NameParts:
    """Name a DAT: ``[<company> - ]<system>[ - <kind>…]``."""
    parts = split_name(dat.name or '')
    company = parts.pop(0) if len(parts) > 1 else None
    return NameParts(company=company, system=parts[0], suffixes=tuple(parts[1:]), date=last_group(dat.file.name))


def fetch(ctx: FetchContext) -> None:
    """Download the packs of the archive.org item."""
    fetch_item(ctx, 'Enhanced-ROMs-2025', 'DATs')


COLLECTIONS = (  # the words in the name of each collection
    ('32X', 'MD+'),
    ('32X', 'MSU-MD'),
    ('Mega CD Hacks',),
    ('Mega Drive', 'Enhanced Colors'),
    ('Mega Drive', 'MD+'),
    ('Mega Drive', 'Mode 1 CD'),
    ('Mega Drive', 'MSU-MD'),
    ('Enhanced Colors', 'Super Famicom'),
    ('Speed Hacks', 'Super Famicom'),
    ('MSU1', 'Super Famicom'),
)

SEED = SeedDefinition(
    name='enhanced', prefix='enhanced', description=__description__, version=__version__,
    fetch=fetch,
    sources=(Source(folder='', namer=name),),
    rules=tuple(
        {'name': ' '.join(words), 'priority': 0 if 'Speed Hacks' in words else 50,
         'rules': [{'key': 'name', 'operator': 'contains', 'value': word} for word in words]}
        for words in COLLECTIONS
    ),
)
