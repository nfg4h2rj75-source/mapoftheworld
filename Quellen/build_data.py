import json, sys

NE = '/tmp/ne/'


def rnd(x, n=2):
    if isinstance(x, list):
        return [rnd(i, n) for i in x]
    return round(x, n)


def load(name):
    return json.load(open(NE + name + '.geojson', encoding='utf-8'))


def rings_of(geom):
    """Nur Aussenringe, als Liste von Ringen."""
    if geom['type'] == 'Polygon':
        return [geom['coordinates'][0]]
    if geom['type'] == 'MultiPolygon':
        return [p[0] for p in geom['coordinates']]
    raise ValueError(geom['type'])


def lines_of(geom):
    if geom['type'] == 'LineString':
        return [geom['coordinates']]
    if geom['type'] == 'MultiLineString':
        return geom['coordinates']
    raise ValueError(geom['type'])


regions = load('ne_50m_geography_regions_polys')
rivers = json.load(open(NE + 'r10.geojson', encoding='utf-8'))
places = load('ne_50m_populated_places')


def region(name):
    for f in regions['features']:
        if f['properties']['NAME'] == name:
            return rnd(rings_of(f['geometry']))
    raise KeyError(name)


def river(names):
    out = []
    for f in rivers['features']:
        if f['properties']['name'] in names:
            out += lines_of(f['geometry'])
    assert out, names
    return rnd(out)


def city(name):
    for f in places['features']:
        if f['properties']['NAME'] == name:
            return rnd(f['geometry']['coordinates'], 3)
    raise KeyError(name)


objs = [
    # id, Name, Ebene, Art, Referenz
    dict(id='bern', name='Bern', layer='staedte', kind='city', ref=dict(pt=city('Bern'))),
    dict(id='kairo', name='Kairo', layer='staedte', kind='city', ref=dict(pt=city('Cairo'))),
    dict(id='tokio', name='Tokio', layer='staedte', kind='city', ref=dict(pt=city('Tokyo'))),
    dict(id='rhein', name='Rhein', layer='fluesse', kind='river', ref=dict(lines=river({'Rhein', 'Rhine', 'Rhin'}))),
    dict(id='nil', name='Nil', layer='fluesse', kind='river', ref=dict(lines=river({'Nile', 'Victoria Nile', 'Albert Nile'}), partial=True)),
    dict(id='donau', name='Donau', layer='fluesse', kind='river', ref=dict(lines=river({'Danube'}))),
    dict(id='mississippi', name='Mississippi', layer='fluesse', kind='river', ref=dict(lines=river({'Mississippi'}))),
    dict(id='island', name='Island', layer='inseln', kind='island', ref=dict(rings=region('ICELAND'))),
    dict(id='madagaskar', name='Madagaskar', layer='inseln', kind='island', ref=dict(rings=region('MADAGASCAR'))),
    dict(id='kuba', name='Kuba', layer='inseln', kind='island', ref=dict(rings=region('CUBA'))),
    dict(id='sahara', name='Sahara', layer='wuesten', kind='area', ref=dict(rings=region('SAHARA'))),
    dict(id='atacama', name='Atacama', layer='wuesten', kind='area', ref=dict(rings=region('DESIERTO DE ATACAMA'))),
    dict(id='alpen', name='Alpen', layer='gebirge', kind='area', ref=dict(rings=region('ALPS'))),
    dict(id='anden', name='Anden', layer='gebirge', kind='area', ref=dict(rings=region('ANDES'))),
]


def st(id_, name, layer, kind, lon, lat, h, label):
    return dict(id=id_, name=name, layer=layer, kind=kind, ref=dict(pt=[lon, lat], h=h, hlabel=label))

falls = [
    st('niagara', 'Niagarafälle', 'wasserfaelle', 'fall', -79.0742, 43.0828, 51, 'Höhe (m)'),
    st('victoria', 'Victoriafälle', 'wasserfaelle', 'fall', 25.8572, -17.9243, 108, 'Höhe (m)'),
    st('iguazu', 'Iguazú-Fälle', 'wasserfaelle', 'fall', -54.4367, -25.6953, 82, 'Höhe (m)'),
    st('rheinfall', 'Rheinfall', 'wasserfaelle', 'fall', 8.6155, 47.6779, 23, 'Höhe (m)'),
    st('angel', 'Angel Falls', 'wasserfaelle', 'fall', -62.5362, 5.9677, 979, 'Höhe (m)'),
    st('yosemite', 'Yosemitefälle', 'wasserfaelle', 'fall', -119.5968, 37.7563, 739, 'Höhe (m)'),
    st('staubbach', 'Staubbachfall', 'wasserfaelle', 'fall', 7.9097, 46.5936, 297, 'Höhe (m)'),
    st('gullfoss', 'Gullfoss', 'wasserfaelle', 'fall', -20.1210, 64.3270, 32, 'Höhe (m)'),
    st('dettifoss', 'Dettifoss', 'wasserfaelle', 'fall', -16.3846, 65.8148, 44, 'Höhe (m)'),
    st('kaieteur', 'Kaieteur-Fälle', 'wasserfaelle', 'fall', -59.4807, 5.1753, 226, 'Höhe (m)'),
    st('jog', 'Jog-Fälle', 'wasserfaelle', 'fall', 74.8125, 14.2294, 253, 'Höhe (m)'),
    st('seljalandsfoss', 'Seljalandsfoss', 'wasserfaelle', 'fall', -19.9886, 63.6156, 60, 'Höhe (m)'),
]
baus = [
    st('eiffelturm', 'Eiffelturm', 'bauwerke', 'bau', 2.2945, 48.8584, 330, 'Höhe (m)'),
    st('burj', 'Burj Khalifa', 'bauwerke', 'bau', 55.2744, 25.1972, 828, 'Höhe (m)'),
    st('goldengate', 'Golden Gate Bridge', 'bauwerke', 'bau', -122.4786, 37.8199, 2737, 'Gesamtlänge (m)'),
    st('gotthard', 'Gotthard-Basistunnel (Nordportal)', 'bauwerke', 'bau', 8.6486, 46.8245, 57000, 'Länge (m)'),
    st('cheops', 'Cheops-Pyramide', 'bauwerke', 'bau', 31.1342, 29.9792, 139, 'Höhe heute (m)'),
    st('oper', 'Sydney Opera House', 'bauwerke', 'bau', 151.2153, -33.8568, 65, 'Höhe (m)'),
    st('taipei', 'Taipei 101', 'bauwerke', 'bau', 121.5654, 25.0340, 508, 'Höhe (m)'),
    st('hoover', 'Hoover-Damm', 'bauwerke', 'bau', -114.7377, 36.0161, 221, 'Höhe (m)'),
    st('millau', 'Viaduc de Millau', 'bauwerke', 'bau', 3.0224, 44.0775, 343, 'Höhe höchster Pfeiler mit Mast (m)'),
    st('kolosseum', 'Kolosseum', 'bauwerke', 'bau', 12.4924, 41.8902, 48, 'Höhe (m)'),
    st('cntower', 'CN Tower', 'bauwerke', 'bau', -79.3871, 43.6426, 553, 'Höhe (m)'),
    st('tajmahal', 'Taj Mahal', 'bauwerke', 'bau', 78.0421, 27.1751, 73, 'Höhe (m)'),
]
objs += falls + baus

# Recherchefragen: ('t', Frage, [[Alternativen je Pflichtteil]], Anzeige) oder ('z', Frage, Wert, Toleranz, 'rel'|'abs', Einheit)
def T(f, ok, a): return dict(q='t', f=f, ok=ok, a=a)
def Z(f, v, tol, mode, u=''): return dict(q='z', f=f, v=v, tol=tol, mode=mode, u=u)
QS = {
    'niagara': [T('Welche zwei Länder trennt der Wasserfall?', [['kanada'], ['usa', 'vereinigte', 'amerika']], 'Kanada und USA'),
                T('In welchen See fliesst der Niagara-Fluss?', [['ontario']], 'Ontariosee')],
    'victoria': [T('An welchem Fluss liegen die Fälle?', [['sambesi', 'zambezi']], 'Sambesi'),
                 T('An der Grenze welcher zwei Länder liegen sie?', [['sambia', 'zambia'], ['simbabwe', 'zimbabwe']], 'Sambia und Simbabwe')],
    'iguazu': [T('An der Grenze welcher zwei Länder liegen sie?', [['argentin'], ['brasil']], 'Argentinien und Brasilien'),
               T('Wie heisst die berühmteste, grösste Fallstufe?', [['teufelsschlund', 'garganta', 'devil']], 'Teufelsschlund')],
    'rheinfall': [T('In welchem Kanton liegt der Rheinfall?', [['schaffhausen']], 'Schaffhausen'),
                  Z('Wie breit ist der Rheinfall ungefähr?', 150, 0.25, 'rel', 'm')],
    'angel': [T('In welchem Land liegen die Angel Falls?', [['venezuela']], 'Venezuela'),
              T('Nach wem sind sie benannt?', [['angel']], 'Jimmie Angel (Pilot)')],
    'yosemite': [T('In welchem US-Bundesstaat liegen sie?', [['kalifornien', 'california']], 'Kalifornien'),
                 T('In welchem Gebirge liegt das Yosemite-Tal?', [['sierra nevada']], 'Sierra Nevada')],
    'staubbach': [T('In welchem Kanton liegt der Staubbachfall?', [['bern']], 'Bern'),
                  T('Bei welchem Ort fällt er ins Tal?', [['lauterbrunnen']], 'Lauterbrunnen')],
    'gullfoss': [T('Welcher Fluss bildet den Gullfoss?', [['hvita']], 'Hvítá'),
                 T('Zu welcher bekannten Touristenroute Islands gehört er?', [['golden', 'gold']], 'Golden Circle')],
    'dettifoss': [T('Welcher Fluss stürzt hier hinab?', [['jokulsa']], 'Jökulsá á Fjöllum'),
                  Z('Wie breit ist der Dettifoss ungefähr?', 100, 0.25, 'rel', 'm')],
    'kaieteur': [T('In welchem Land liegen die Kaieteur-Fälle?', [['guyana']], 'Guyana'),
                 T('Wie heisst der Fluss?', [['potaro']], 'Potaro')],
    'jog': [T('In welchem Land liegen die Jog-Fälle?', [['indien', 'india']], 'Indien'),
            T('Wie heisst der Fluss?', [['sharavathi', 'sharavati']], 'Sharavathi')],
    'seljalandsfoss': [T('In welchem Land liegt er?', [['island', 'iceland']], 'Island'),
                       T('Aus welchem Gletscher-Vulkan stammt sein Wasser?', [['eyjafjalla']], 'Eyjafjallajökull')],
    'eiffelturm': [Z('In welchem Jahr wurde der Eiffelturm eröffnet?', 1889, 1, 'abs'),
                   T('Aus welchem Material besteht er?', [['eisen', 'stahl']], 'Schmiedeeisen')],
    'burj': [T('In welcher Stadt steht der Burj Khalifa?', [['dubai']], 'Dubai'),
             Z('In welchem Jahr wurde er eröffnet?', 2010, 1, 'abs')],
    'goldengate': [T('Welche Stadt liegt am südlichen Ende der Brücke?', [['francisco']], 'San Francisco'),
                   Z('In welchem Jahr wurde sie eröffnet?', 1937, 1, 'abs')],
    'gotthard': [T('Wie heissen die beiden Portal-Orte des Tunnels? (Nord und Süd)', [['erstfeld'], ['bodio']], 'Erstfeld und Bodio'),
                 Z('In welchem Jahr wurde der Tunnel eröffnet?', 2016, 1, 'abs')],
    'cheops': [T('Bei welcher Stadt steht die Cheops-Pyramide?', [['gizeh', 'giza', 'gisa']], 'Gizeh'),
               Z('Wie viele grosse Pyramiden stehen auf dem Plateau von Gizeh?', 3, 0, 'abs')],
    'oper': [Z('In welchem Jahr wurde das Opernhaus eröffnet?', 1973, 1, 'abs'),
             T('Wie heisst der Architekt?', [['utzon']], 'Jørn Utzon')],
    'taipei': [Z('In welchem Jahr wurde Taipei 101 eröffnet?', 2004, 1, 'abs'),
               T('Wie heisst die grosse Vorrichtung gegen Wind und Erdbeben im Turm?', [['tilger', 'pendel', 'dampfer', 'daempfer', 'damper']], 'Tilgerpendel (Dämpfer)')],
    'hoover': [T('Welchen Fluss staut der Damm?', [['colorado']], 'Colorado River'),
               T('Wie heisst der Stausee?', [['mead']], 'Lake Mead')],
    'millau': [T('Welchen Fluss überquert das Viadukt?', [['tarn']], 'Tarn'),
               T('Wie heisst der britische Architekt?', [['foster']], 'Norman Foster')],
    'kolosseum': [T('In welcher Stadt steht das Kolosseum?', [['rom', 'roma']], 'Rom'),
                  Z('In welchem Jahr nach Christus wurde es eröffnet?', 80, 5, 'abs')],
    'cntower': [T('In welcher Stadt steht der CN Tower?', [['toronto']], 'Toronto'),
                Z('In welchem Jahr wurde er eröffnet?', 1976, 1, 'abs')],
    'tajmahal': [T('Bei welcher Stadt steht das Taj Mahal?', [['agra']], 'Agra'),
                 T('Für wen liess Shah Jahan das Grabmal bauen?', [['mumtaz']], 'Mumtaz Mahal (seine Frau)')],
}
for _o in objs:
    if _o['id'] in QS:
        _o['fragen'] = QS[_o['id']]

def route(id_, name, pts, tol=300):
    return dict(id=id_, name=name, layer='geschichte', kind='route', ref=dict(lines=[pts], tol=tol))

def gpt(id_, name, lon, lat):
    return dict(id=id_, name=name, layer='geschichte', kind='city', ref=dict(pt=[lon, lat]))

geschichte = [
    route('kolumbus', 'Kolumbus: erste Reise (1492)', [[-6.9, 37.2], [-17.1, 28.1], [-40, 28.5], [-60, 26.5], [-74.5, 24.1]]),
    route('vascodagama', 'Vasco da Gama: Seeweg nach Indien (1497/98)', [[-9.1, 38.7], [-17, 28], [-23, 15], [-20, 0], [-12, -20], [-2, -32], [18.4, -34.4], [27, -33.5], [32, -28], [36, -22], [40.5, -15], [40.1, -3.2], [58, 3], [75.8, 11.25]], tol=400),
    dict(id='dreieckshandel', name='Dreieckshandel: Europa – Westafrika – Karibik – Europa (ein Kreis)', layer='geschichte', kind='route', ref=dict(tol=300, legs=True, lines=[
        [[-3, 53.4], [-12, 43], [-17, 22], [-14, 10], [0, 5]],
        [[0, 5], [-20, 8], [-40, 10], [-59.6, 13.1]],
        [[-59.6, 13.1], [-65, 25], [-45, 36], [-25, 45], [-8, 50], [-3, 53.4]]])),
    route('wikinger', 'Wikinger: Island – Grönland – Neufundland (um 1000)', [[-21.9, 64.1], [-43.9, 60.0], [-55.6, 51.6]]),
    route('titanicroute', 'Titanic: Jungfernfahrt 1912 bis zum Untergang', [[-1.4, 50.9], [-1.6, 49.65], [-8.3, 51.85], [-30, 49], [-49.95, 41.73]]),
    st('titanic', 'Fundstelle Titanic', 'geschichte', 'bau', -49.9469, 41.7325, 3800, 'Wassertiefe (m)'),
    gpt('kalikut', 'Kalikut (Ankunft Vasco da Gamas 1498)', 75.78, 11.25),
    gpt('kapgh', 'Kap der Guten Hoffnung', 18.47, -34.36),
    gpt('sansalvador', 'San Salvador (erste Landung Kolumbus 1492)', -74.45, 24.06),
    gpt('lanse', "L'Anse aux Meadows (Wikinger)", -55.62, 51.64),
    gpt('jamestown', 'Jamestown (1607)', -76.78, 37.21),
]
objs += geschichte

core = ['bern', 'rhein', 'nil', 'island', 'sahara', 'alpen', 'dreieckshandel']
pool = [o['id'] for o in objs if o['id'] not in core and o['layer'] not in ('wasserfaelle', 'bauwerke', 'geschichte')]
pools = [dict(ids=pool, draw=4), dict(ids=[o['id'] for o in falls], draw=3), dict(ids=[o['id'] for o in baus], draw=3), dict(ids=[o['id'] for o in geschichte if o['id'] not in core], draw=5)]

# Basiskarte: Laender ohne Beschriftung, Seen
land = load('ne_110m_admin_0_countries')
lakes = load('ne_110m_lakes')
outline = load('ne_110m_land')


def slim(fc):
    feats = []
    for f in fc['features']:
        g = f['geometry']
        g = dict(type=g['type'], coordinates=rnd(g['coordinates']))
        feats.append(dict(type='Feature', properties={}, geometry=g))
    return dict(type='FeatureCollection', features=feats)


labels = [[f['properties']['NAME_DE'], round(f['properties']['LABEL_X'], 2), round(f['properties']['LABEL_Y'], 2), f['properties']['MIN_LABEL']] for f in land['features'] if f['properties'].get('NAME_DE')]
data = dict(labels=labels, objs=objs, core=core, pools=pools, land=slim(land), lakes=slim(lakes), outline=slim(outline))
s = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
open('/home/claude/karte/data.json', 'w', encoding='utf-8').write(s)
print(len(s) // 1024, 'KB', len(objs), 'Objekte, Pool', len(pool))
