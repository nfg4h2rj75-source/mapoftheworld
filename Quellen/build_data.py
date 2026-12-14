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
    st('towerbridge', 'Tower Bridge', 'bauwerke', 'bau', -0.0754, 51.5055, 65, 'Höhe der Türme (m)'),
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
    'rheinfall': [T('In welchem Kanton liegt der Rheinfall? (Er liegt in zwei Kantonen, einer genügt.)', [['schaffhausen', 'zuerich', 'zurich']], 'Schaffhausen oder Zürich'),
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
    'towerbridge': [T('Welchen Fluss überquert die Tower Bridge?', [['themse', 'thames']], 'Themse'),
                    Z('In welchem Jahr wurde sie eröffnet?', 1894, 1, 'abs'),
                    T('Wie heisst der Architekt, der sie entworfen hat?', [['jones']], 'Horace Jones')],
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
    'titanic': [T('Wie hiess das Schiff, das die Überlebenden aus den Rettungsbooten aufnahm?', [['carpathia']], 'Carpathia'),
                Z('In welchem Jahr wurde das Wrack gefunden?', 1985, 0, 'abs')],
}
for _o in objs:
    if _o['id'] in QS:
        _o['fragen'] = QS[_o['id']]
# Kurztext (Vorlage) und Foto von Wikimedia Commons; erst nach Wikipedia-Abgleich gültig
for _o in objs:
    if _o['id'] == 'towerbridge':
        _o['kurz'] = 'Die Brücke ist eines der bekanntesten Wahrzeichen Londons. Ihre Mitte lässt sich hochklappen, damit auch hohe Schiffe hindurchfahren können. Die beiden Türme sind oben durch Gänge verbunden, die man als Besucher begehen kann.'
        _o['foto'] = dict(url='https://upload.wikimedia.org/wikipedia/commons/thumb/6/69/Tower_Bridge_from_London_City_Hall_2015.jpg/960px-Tower_Bridge_from_London_City_Hall_2015.jpg', seite='https://commons.wikimedia.org/wiki/File:Tower_Bridge_from_London_City_Hall_2015.jpg', urheber='Colin', lizenz='CC BY-SA 4.0')

# Fotos der Bauwerke (Wikimedia Commons, Auswahl Frank 8.12.2026); Cheops und Gotthard noch ohne Foto
FOTOS = {
 "eiffelturm": {
  "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a8/Tour_Eiffel_Wikimedia_Commons.jpg/960px-Tour_Eiffel_Wikimedia_Commons.jpg",
  "seite": "https://commons.wikimedia.org/wiki/File:Tour_Eiffel_Wikimedia_Commons.jpg",
  "urheber": "Benh Lieu Song",
  "lizenz": "Public domain"
 },
 "burj": {
  "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a6/Burj_Khalifa_(16260269606).jpg/960px-Burj_Khalifa_(16260269606).jpg",
  "seite": "https://commons.wikimedia.org/wiki/File:Burj_Khalifa_(16260269606).jpg",
  "urheber": "Laika ac",
  "lizenz": "CC BY-SA 2.0"
 },
 "goldengate": {
  "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c7/Golden_Gate_Bridge_as_seen_from_Marshall%E2%80%99s_Beach,_March_2018.jpg/960px-Golden_Gate_Bridge_as_seen_from_Marshall%E2%80%99s_Beach,_March_2018.jpg",
  "seite": "https://commons.wikimedia.org/wiki/File:Golden_Gate_Bridge_as_seen_from_Marshall%E2%80%99s_Beach,_March_2018.jpg",
  "urheber": "Frank Schulenburg",
  "lizenz": "CC BY-SA 4.0"
 },
 "oper": {
  "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3b/Sydney_(AU),_Opera_House_--_2019_--_3061-4.jpg/960px-Sydney_(AU),_Opera_House_--_2019_--_3061-4.jpg",
  "seite": "https://commons.wikimedia.org/wiki/File:Sydney_(AU),_Opera_House_--_2019_--_3061-4.jpg",
  "urheber": "Dietmar Rabich",
  "lizenz": "CC BY-SA 4.0"
 },
 "taipei": {
  "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/2d/Taipei_Taiwan_Taipei-101-Tower-01.jpg/960px-Taipei_Taiwan_Taipei-101-Tower-01.jpg",
  "seite": "https://commons.wikimedia.org/wiki/File:Taipei_Taiwan_Taipei-101-Tower-01.jpg",
  "urheber": "CEphoto, Uwe Aranas",
  "lizenz": "CC BY-SA 3.0"
 },
 "hoover": {
  "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/2c/Hoover_Dam_and_Black_Canyon_seen_from_the_Mike_O'Callaghan%E2%80%93Pat_Tillman_Memorial_Bridge,_panorama,_Arizona%E2%80%93Nevada.jpg/960px-Hoover_Dam_and_Black_Canyon_seen_from_the_Mike_O'Callaghan%E2%80%93Pat_Tillman_Memorial_Bridge,_panorama,_Arizona%E2%80%93Nevada.jpg",
  "seite": "https://commons.wikimedia.org/wiki/File:Hoover_Dam_and_Black_Canyon_seen_from_the_Mike_O'Callaghan%E2%80%93Pat_Tillman_Memorial_Bridge,_panorama,_Arizona%E2%80%93Nevada.jpg",
  "urheber": "Christian David",
  "lizenz": "CC BY-SA 4.0"
 },
 "millau": {
  "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/ed/Creissels_et_Viaduct_de_Millau.jpg/960px-Creissels_et_Viaduct_de_Millau.jpg",
  "seite": "https://commons.wikimedia.org/wiki/File:Creissels_et_Viaduct_de_Millau.jpg",
  "urheber": "Stefan Krause",
  "lizenz": "CC BY-SA 3.0"
 },
 "kolosseum": {
  "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/53/Colosseum_in_Rome,_Italy_-_April_2007.jpg/960px-Colosseum_in_Rome,_Italy_-_April_2007.jpg",
  "seite": "https://commons.wikimedia.org/wiki/File:Colosseum_in_Rome,_Italy_-_April_2007.jpg",
  "urheber": "Diliff",
  "lizenz": "CC BY-SA 2.5"
 },
 "cntower": {
  "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/96/Toronto_-_ON_-_Toronto_Harbourfront7.jpg/960px-Toronto_-_ON_-_Toronto_Harbourfront7.jpg",
  "seite": "https://commons.wikimedia.org/wiki/File:Toronto_-_ON_-_Toronto_Harbourfront7.jpg",
  "urheber": "Wladyslaw",
  "lizenz": "CC BY-SA 3.0"
 },
 "tajmahal": {
  "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/74/Taj_Mahal,_Agra,_India_edit2.jpg/960px-Taj_Mahal,_Agra,_India_edit2.jpg",
  "seite": "https://commons.wikimedia.org/wiki/File:Taj_Mahal,_Agra,_India_edit2.jpg",
  "urheber": "Yann, bearbeitet von King of Hearts",
  "lizenz": "CC BY-SA 4.0"
 }
}
for _o in objs:
    if _o['id'] in FOTOS:
        _o['foto'] = FOTOS[_o['id']]

# Kurztexte der Bauwerke (8.12.2026, gegen de.wikipedia geprüft und korrigiert)
KURZ = {
 "eiffelturm": "Der Turm entstand für eine Weltausstellung und sollte danach eigentlich wieder abgebaut werden. Er blieb stehen und ist heute eines der meistbesuchten Wahrzeichen der Welt. Lange Zeit war er das höchste Bauwerk der Erde.",
 "burj": "Dieses Hochhaus ist das höchste Gebäude der Welt und hat 163 nutzbare Etagen. Sein Grundriss ist Y-förmig, und drei Gebäudesäulen stützen sich dabei gegenseitig.",
 "goldengate": "Die Hängebrücke überspannt die Einfahrt zu einer grossen Meeresbucht. Bei ihrer Eröffnung hatte sie die grösste Spannweite aller Hängebrücken der Welt. Ihre rote Farbe heisst «International Orange» und fällt auch im Nebel auf.",
 "gotthard": "Der Tunnel führt als Teil der Neuen Eisenbahn-Alpentransversale tief unter einem Gebirge hindurch und ist der längste Eisenbahntunnel der Welt. Weil er so tief liegt, fahren die Züge fast ohne Steigung. Das verkürzt die Reisezeit zwischen Nord und Süd.",
 "cheops": "Die Pyramide diente als Grabmal für einen Pharao des Alten Ägypten. Sie ist das einzige der sieben Weltwunder der Antike, das noch steht. Die Steinblöcke wurden ohne Maschinen aufgeschichtet.",
 "oper": "Das Opernhaus steht direkt am Hafen. Sein Dach besteht aus gekrümmten Schalen, die beim Bau grosse Probleme machten. Es gehört zum UNESCO-Welterbe und wurde viel länger und teurer als geplant.",
 "taipei": "Dieses Hochhaus war nach seiner Fertigstellung das höchste Gebäude der Welt. Seine Tragstruktur ist einem Bambusrohr nachempfunden, das Design erinnert an eine Pagode. Es steht in einer der aktivsten Erdbebenregionen der Welt.",
 "hoover": "Der Damm ist eine riesige Staumauer in einer Schlucht mitten in der Wüste. Er wurde während der Weltwirtschaftskrise gebaut, regelt die Wasserabgabe an mehrere Bundesstaaten und erzeugt Strom. Der Stausee dahinter ist der grösste der USA.",
 "millau": "Das Viadukt ist eine Schrägseilbrücke über ein tiefes Tal in Südfrankreich. Sie gehört zu den höchsten Brücken der Welt. Die Fahrbahn wird von sieben schlanken Pfeilern getragen.",
 "kolosseum": "Das Amphitheater war der Schauplatz von Gladiatorenkämpfen und Tierhetzen. Es fasste zehntausende Zuschauer, die durch viele Eingänge schnell hinein und hinaus gelangten. Heute ist es eine Ruine, weil Erdbeben und Steinraub Teile zerstört haben.",
 "cntower": "Der Turm wurde als Fernseh- und Funkturm gebaut. Jahrzehntelang war er das höchste freistehende Bauwerk der Welt. Besucher können oben auf einem Glasboden stehen und senkrecht in die Tiefe schauen.",
 "tajmahal": "Das Grabmal aus weissem Marmor gehört zum UNESCO-Welterbe. Ein Herrscher des Mogulreichs liess es im 17. Jahrhundert errichten. Die vier Türme an den Ecken sind leicht vom Gebäude weg geneigt, damit sie bei einem Erdbeben nicht auf das Hauptgebäude stürzen."
}
for _o in objs:
    if _o['id'] in KURZ:
        _o['kurz'] = KURZ[_o['id']]

def route(id_, name, pts, tol=300):
    return dict(id=id_, name=name, layer='geschichte', kind='route', ref=dict(lines=[pts], tol=tol))

def gpt(id_, name, lon, lat):
    return dict(id=id_, name=name, layer='geschichte', kind='city', ref=dict(pt=[lon, lat]))

geschichte = [
    route('kolumbus', 'Kolumbus: erste Reise (1492)', [[-6.9, 37.2], [-17.1, 28.1], [-40, 28.5], [-60, 26.5], [-74.5, 24.1]]),
    route('vascodagama', 'Vasco da Gama: Seeweg nach Indien (1497/98)', [[-9.1, 38.7], [-17, 28], [-23, 15], [-20, 0], [-12, -20], [-2, -32], [18.4, -34.4], [27, -33.5], [32, -28], [36, -22], [40.5, -15], [40.1, -3.2], [58, 3], [75.8, 11.25]], tol=400),
    dict(id='dreieckshandel', name='Dreieckshandel: Europa – Westafrika – Karibik – Europa (ein Dreieck)', layer='geschichte', kind='route', ref=dict(tol=650, legs=True, lines=[
        [[-3, 48], [-14, 10]],
        [[-14, 10], [-65, 17]],
        [[-65, 17], [-3, 48]]])),
    route('wikinger', 'Wikinger: Island – Grönland – Neufundland (um 1000)', [[-21.9, 64.1], [-43.9, 60.0], [-55.6, 51.6]]),
    route('titanicroute', 'Titanic: Jungfernfahrt 1912 bis zum Untergang', [[-1.4, 50.9], [-1.6, 49.65], [-8.3, 51.85], [-30, 49], [-49.95, 41.73]]),
    st('titanic', 'Fundstelle Titanic', 'geschichte', 'bau', -49.9469, 41.7325, 3800, 'Wassertiefe (m)'),
    gpt('kalikut', 'Kalikut (Ankunft Vasco da Gamas 1498)', 75.78, 11.25),
    gpt('kapgh', 'Kap der Guten Hoffnung', 18.47, -34.36),
    gpt('sansalvador', 'San Salvador (erste Landung Kolumbus 1492)', -74.45, 24.06),
    gpt('lanse', "L'Anse aux Meadows (Wikinger)", -55.62, 51.64),
    gpt('jamestown', 'Jamestown (1607)', -76.78, 37.21),
]
geschichte += [
    route('magellan', 'Magellan: Weltumsegelung (1519–1522)', [[-6.3, 36.8], [-17, 28], [-35, -5], [-45, -23], [-57, -36], [-68, -50], [-70.9, -52.6], [-75, -50], [-100, -35], [-140, -10], [-170, 0], [-180, 8], [145, 13], [125, 10], [119, 0], [110, -8], [60, -30], [20, -36], [10, -10], [-10, 20], [-6.3, 36.8]], 400),
    gpt('ruetli', 'Rütli (Wiese am Vierwaldstättersee)', 8.5944, 46.9775),
    gpt('hiroshima', 'Hiroshima', 132.4553, 34.3853),
    gpt('tschernobyl', 'Tschernobyl', 30.1, 51.2767),
    gpt('verdun', 'Verdun', 5.3844, 49.16),
]
objs += geschichte

import pool_extra
_n0 = len(objs)
pool_extra.mk_pool(objs, region, river, rnd)
_new = objs[_n0:]
_seen = set(); _dup = [o['id'] for o in objs if (o['id'] in _seen) or _seen.add(o['id'])]
assert not _dup, _dup
DROP_LAYERS = ('geschichte', 'gradnetz')  # von Frank am 7.12. gestrichen
objs = [o for o in objs if o['layer'] not in DROP_LAYERS]
# Kern für alle Schüler (Vorschlag 14.12.2026, von Frank bestätigt); alle übrigen Objekte sind Wahlobjekte
core = ["asien", "afrika", "nordamerika", "suedamerika", "antarktis", "europa", "australien", "atlantik", "pazifik", "indischer", "mittelmeer", "nordsee", "ostsee", "schwarzes", "rotes", "karibik", "kaspi", "rhein", "nil", "donau", "amazonas", "mississippi", "jangtse", "ganges", "wolga", "kongo", "rhone", "sueskanal", "panamakanal", "alpen", "anden", "himalaya", "rocky", "ural", "pyrenaeen", "atlas", "sahara", "atacama", "namib", "amazonasbecken", "taiga", "island", "madagaskar", "groenland", "britinseln", "japan", "neuseeland", "skandinavien", "iberien", "apennin_hi", "arabhi", "bern", "london", "paris", "berlin", "rom", "madrid", "wien", "moskau", "istanbul", "kairo", "newyork", "washington", "rio", "peking", "tokio", "neudelhi", "sydney", "kapstadt", "ch_zuerich", "ch_basel", "ch_genf", "ch_lausanne", "ch_luzern", "ch_stgallen", "ch_lugano", "ch_chur", "ch_laupen", "ch_thun", "ch_freiburg", "ch_matterhorn", "ch_jungfrau", "ch_genfersee", "ch_bodensee", "ch_vierwaldst", "ch_thunersee", "ch_murtensee", "ch_aare", "ch_jura", "eiffelturm", "cheops", "kolosseum", "gotthard", "goldengate", "tajmahal", "niagara", "rheinfall", "vesuv", "aetna", "grandcanyon", "kilimandscharo", "totesmeer", "everest", "marianen"]
def ids_of(layer): return [o['id'] for o in objs if o['layer'] == layer and o['id'] not in core]
# Wie viele Objekte pro Schüler aus welcher Gruppe gezogen werden (Summe + Kernobjekte = 40). Zahl hier ändern, dann neu bauen.
DRAW = dict(kontinente=1, wuesten=2, inseln=3, meere=2, fluesse=3, gebirge=2, staedte=4, schweiz=4, wasserfaelle=2, bauwerke=3, vulkane=2, naturwunder=1, rekorde=2)
pools = []  # keine Ziehung mehr: Kern für alle, Wahlobjekte frei (DRAW bleibt als alter Stand stehen)
print('Objekte pro Schüler:', len(core) + sum(DRAW.values()))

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
INFO = {
    'dreieckshandel': 'Du zeichnest das ganze Dreieck in einem Zug: von Europa nach Westafrika, weiter über den Atlantik in die Karibik und zurück nach Europa. Schiffe brachten Waffen, Stoffe und Alkohol nach Westafrika und tauschten sie dort gegen versklavte Menschen. Diese wurden unter schrecklichen Bedingungen nach Amerika verschleppt, man nennt diese Überfahrt «Middle Passage». In Amerika mussten sie auf Plantagen arbeiten, und die Schiffe kehrten mit Zucker, Baumwolle, Tabak und Kaffee zurück. Insgesamt wurden über zehn Millionen Menschen verschleppt. Der Handel machte europäische Hafenstädte reich, und auch Schweizer Firmen und Familien verdienten daran. Er prägt Amerika, Afrika und Europa bis heute.',
    'kolumbus': 'Du zeichnest die erste Reise von Christoph Kolumbus von Spanien aus quer über den Atlantik. Er wollte im Auftrag des spanischen Königspaares einen westlichen Seeweg nach Asien finden. Die Reise führte über die Kanarischen Inseln und dauerte rund zehn Wochen. Am 12. Oktober 1492 erreichte er eine Insel der Bahamas, hielt sie aber für einen Teil Indiens. Damit begann der dauerhafte Kontakt zwischen Europa und Amerika. Für die Menschen dort bedeutete er Eroberung, Krankheiten und den Verlust ihres Landes.',
    'vascodagama': 'Du zeichnest die Reise von Vasco da Gama von Portugal um ganz Afrika herum bis nach Indien. Er fuhr 1497 in Lissabon los, umsegelte das Kap der Guten Hoffnung und erreichte nach fast einem Jahr die Küste Indiens. Es war der erste Seeweg von Europa nach Asien. Vorher mussten Gewürze wie Pfeffer über Händler im Nahen Osten und Venedig gekauft werden, und das machte sie teuer. Portugal konnte nun selber handeln und baute Stützpunkte entlang der Küsten auf. Das war der Anfang der europäischen Kolonialreiche in Asien.',
    'wikinger': 'Du zeichnest die Reise der Wikinger von Island über Grönland nach Neufundland. Um das Jahr 985 gründete Erik der Rote eine Siedlung auf Grönland, und sein Sohn Leif Eriksson fuhr weiter nach Westen. Er kam um das Jahr 1000 an eine Küste, die er «Vinland» nannte. Die Wikinger waren damit rund 500 Jahre vor Kolumbus in Nordamerika. Ihre Siedlung hielt aber nicht lange, deshalb blieb die Reise ohne grosse Folgen. Erst 1960 wurden Spuren davon in Kanada gefunden.',
    'titanicroute': 'Du zeichnest den Weg der Titanic auf ihrer ersten und letzten Reise im April 1912. Sie fuhr in Southampton los, hielt in Cherbourg in Frankreich und in Queenstown in Irland und nahm dann Kurs auf New York. In der Nacht vom 14. auf den 15. April rammte sie mitten im Atlantik einen Eisberg und sank. Rund 1500 Menschen starben, denn es hatte zu wenig Rettungsboote. Man hatte das Schiff für unsinkbar gehalten. Danach wurden neue Sicherheitsregeln für Schiffe beschlossen, zum Beispiel genug Rettungsboote für alle und Funkwache rund um die Uhr.',
    'titanic': 'Du markierst die Stelle, an der das Wrack der Titanic am Meeresboden liegt. Das Wrack wurde erst 1985 vom Forscher Robert Ballard gefunden, rund 70 Jahre nach dem Untergang. Es liegt in etwa 3800 Metern Tiefe, weit südöstlich von Neufundland, und ist in zwei grosse Teile zerbrochen. In dieser Tiefe ist es dunkel und sehr kalt, und der Druck ist riesig. Nur Tauchroboter und Spezial-U-Boote kommen hin. Das Wrack zeigt, wie das Schiff beim Untergang zerbrach.',
    'kalikut': 'Du markierst die Hafenstadt Kalikut (heute Kozhikode) an der Westküste Indiens. Dort landete Vasco da Gama im Mai 1498 als erster Europäer auf dem Seeweg. Kalikut war ein reicher Handelshafen, vor allem für Pfeffer und andere Gewürze. Händler aus Arabien, Ostafrika und China trafen sich hier. Der örtliche Herrscher war an den Waren der Portugiesen nicht sehr interessiert, und es gab bald Streit. Trotzdem war das Ziel der Reise erreicht: Europa hatte einen Seeweg nach Indien.',
    'kapgh': 'Du markierst das Kap der Guten Hoffnung an der Südwestspitze Afrikas. Der Portugiese Bartolomeu Dias umsegelte es 1488 als erster Europäer und nannte es zuerst «Kap der Stürme». Der König taufte es um, weil es Hoffnung auf den Seeweg nach Indien machte. Die Stelle ist wichtig, weil man dort von der Atlantikküste in den Indischen Ozean abbiegt. Der südlichste Punkt Afrikas liegt übrigens etwas weiter östlich beim Kap Agulhas. Bis zum Bau des Suezkanals 1869 fuhren fast alle Schiffe zwischen Europa und Asien um dieses Kap.',
    'sansalvador': 'Du markierst die Insel der Bahamas, auf der Kolumbus am 12. Oktober 1492 zum ersten Mal Land betrat. Er nannte sie San Salvador, auf Deutsch «Heiliger Erlöser». Die Menschen dort, die Taíno, nannten sie Guanahani. Kolumbus nahm die Insel für Spanien in Besitz, obwohl sie dort schon lange lebten. Welche Insel er genau meinte, ist unter Historikern umstritten. Eine Insel der Bahamas heisst heute San Salvador.',
    'lanse': 'Du markierst L\'Anse aux Meadows an der Nordspitze der Insel Neufundland in Kanada. Hier fand man 1960 die Reste einer Wikingersiedlung mit Häusern aus Torf und Holz. Sie ist bis heute der einzige sichere Beweis, dass die Wikinger rund um das Jahr 1000 in Nordamerika waren. Das war rund 500 Jahre vor Kolumbus. Die Siedler blieben nur wenige Jahre, wahrscheinlich wegen Streit mit den Menschen, die schon dort lebten, und wegen der weiten Wege. Der Ort gehört zum UNESCO-Welterbe.',
    'jamestown': 'Du markierst Jamestown im heutigen US-Bundesstaat Virginia, die erste dauerhafte englische Siedlung in Nordamerika. Sie wurde 1607 von der Virginia Company gegründet, einer Handelsgesellschaft aus London. Die ersten Jahre waren hart, viele Siedler starben an Hunger und Krankheiten. Gerettet hat die Kolonie der Anbau von Tabak, der in England gut verkauft wurde. 1619 kamen die ersten Afrikaner nach Virginia, die zur Arbeit gezwungen wurden. Jamestown ist der Anfang der Geschichte der 13 Kolonien und damit der USA.',
}
for _o in objs:
    if _o['id'] in INFO:
        _o['info'] = INFO[_o['id']]

KARTE = dict(gradnetz='politisch', kontinente='politisch', meere='politisch', schweiz='politisch', vulkane='satellit', naturwunder='satellit', staedte='politisch', fluesse='physisch', inseln='physisch', gebirge='physisch', wuesten='physisch', wasserfaelle='satellit', bauwerke='satellit', geschichte='politisch')
for _o in objs:
    _o['karte'] = KARTE.get(_o['layer'], 'politisch')
data = dict(labels=labels, objs=objs, core=core, pools=pools, land=slim(land), lakes=slim(lakes), outline=slim(outline))
s = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
open('/home/claude/karte/data.json', 'w', encoding='utf-8').write(s)
print(len(s) // 1024, 'KB', len(objs), 'Objekte im Pool')
