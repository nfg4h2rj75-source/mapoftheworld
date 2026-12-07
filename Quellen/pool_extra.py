# Erweiterter Pool (Stand 7.12.): Orte aus Franks Bewertungsdokument und Auswahlliste.
# Koordinaten und Referenzflächen: Natural Earth bzw. von Hand (Näherung, siehe Dokumentation). Fragen folgen nach Wikipedia-Abgleich.
def mk_pool(objs, region, river, rnd):
    def add(o): objs.append(o)
    def pt(id_, name, layer, kind, lon, lat, ok=None, near=None):
        ref = dict(pt=[lon, lat])
        if ok: ref['ok'] = ok; ref['near'] = near or ok * 3
        add(dict(id=id_, name=name, layer=layer, kind=kind, ref=ref))
    def rg(id_, name, layer, kind, rings, ok=None, near=None):
        ref = dict(rings=rings)
        if ok: ref['ok'] = ok; ref['near'] = near or ok * 3
        add(dict(id=id_, name=name, layer=layer, kind=kind, ref=ref))
    def ln(id_, name, layer, lines, tol, legs=False, partial=False):
        ref = dict(lines=lines, tol=tol)
        if legs: ref['legs'] = True
        if partial: ref['partial'] = True
        add(dict(id=id_, name=name, layer=layer, kind='route' if layer == 'gradnetz' else 'river', ref=ref))
    def rv(id_, name, names, tol=None, partial=False):
        ln(id_, name, 'fluesse', river(names), tol or 90, partial=partial)
    R = lambda n: region(n)

    def par(la): return [[lo, la] for lo in range(-180, 181, 10)]
    # --- Gradnetz (Linien)
    ln('aequator', 'Äquator', 'gradnetz', [par(0)], 150)
    ln('wendekreis_n', 'Wendekreis des Krebses (nördlicher Wendekreis)', 'gradnetz', [par(23.44)], 150)
    ln('wendekreis_s', 'Wendekreis des Steinbocks (südlicher Wendekreis)', 'gradnetz', [par(-23.44)], 150)
    ln('polarkreis_n', 'Nördlicher Polarkreis', 'gradnetz', [par(66.56)], 150)
    ln('polarkreis_s', 'Südlicher Polarkreis', 'gradnetz', [par(-66.56)], 150)
    ln('nullmeridian', 'Nullmeridian', 'gradnetz', [[[0, la] for la in range(-80, 81, 10)]], 150)
    ln('datumsgrenze', 'Datumsgrenze (ungefähr bei 180°)', 'gradnetz', [[[180, 70], [180, 0], [180, -60]]], 600)
    # --- Kontinente
    for i, n, rn in [('asien', 'Asien', 'ASIA'), ('afrika', 'Afrika', 'AFRICA'), ('nordamerika', 'Nordamerika', 'NORTH AMERICA'), ('suedamerika', 'Südamerika', 'SOUTH AMERICA'), ('antarktis', 'Antarktis', 'ANTARCTICA'), ('europa', 'Europa', 'EUROPE'), ('australien', 'Australien (Kontinent)', 'AUSTRALIA')]:
        rg(i, n, 'kontinente', 'area', R(rn))
    # --- Trockenräume und Waldgebiete
    rg('arabwueste', 'Arabische Wüste (Rub al-Chali, Arabische Halbinsel)', 'wuesten', 'area', R('RUB’ AL KHALI'))
    rg('kasachen', 'Kasachensteppe', 'wuesten', 'area', R('KAZAKH STEPPE'))
    rg('namib', 'Namibwüste', 'wuesten', 'area', R('NAMIB DESERT'))
    rg('sahel', 'Sahel', 'wuesten', 'area', R('SAHEL'))
    rg('sandwueste', 'Große Sandwüste (Australien)', 'wuesten', 'area', R('GREAT SANDY DESERT'))
    rg('victoriawueste', 'Große Victoria-Wüste', 'wuesten', 'area', R('GREAT VICTORIA DESERT'))
    rg('amazonasbecken', 'Amazonasbecken', 'wuesten', 'area', R('AMAZON BASIN'))
    rg('kongobecken', 'Kongobecken', 'wuesten', 'area', R('CONGO BASIN'))
    rg('taiga', 'Sibirische Taiga (ungefähr)', 'wuesten', 'area', [[[30, 60], [60, 66], [100, 70], [140, 68], [165, 64], [160, 55], [130, 52], [90, 54], [60, 56], [30, 58]]])
    # --- Halbinseln und Inseln
    for i, n, rn in [('alaska', 'Alaska', 'ALASKA'), ('arabhi', 'Arabische Halbinsel', 'ARABIAN PENINSULA'), ('azoren', 'Azoren', 'AÇORES'), ('balearen', 'Balearen (Ibiza, Mallorca, Menorca)', 'Balearic Islands'), ('borneo', 'Borneo', 'BORNEO'), ('britinseln', 'Britische Inseln', 'BRITISH ISLES'), ('falkland', 'Falklandinseln', 'FALKLAND IS.'), ('feuerland', 'Feuerland', 'TIERRA DEL FUEGO'), ('florida', 'Florida', 'FLORIDA'), ('groenland', 'Grönland', 'GREENLAND'), ('malakka', 'Malaiische Halbinsel (Malakka)', 'MALAY PENINSULA'), ('hispaniola', 'Hispaniola', 'HISPANIOLA'), ('iberien', 'Iberische Halbinsel', 'PENÍNSULA IBÉRICA'), ('indien', 'Indien (Subkontinent)', 'INDIA'), ('japan', 'Japanische Inseln', 'JAPAN'), ('java', 'Java', 'JAVA'), ('kanaren', 'Kanarische Inseln', 'ISLAS CANARIAS'), ('korea', 'Koreanische Halbinsel', 'KOREA'), ('korsika', 'Korsika', 'Corse'), ('neufundland', 'Neufundland', 'ISLAND OF NEWFOUNDLAND'), ('neuguinea', 'Neuguinea', 'NEW GUINEA'), ('neuseeland', 'Neuseeland', 'NEW ZEALAND'), ('niederkalifornien', 'Niederkalifornien (Baja California)', 'BAJA CALIFORNIA'), ('philippinen', 'Philippinen', 'PHILIPPINES'), ('sardinien', 'Sardinien', 'Sardegna'), ('sizilien', 'Sizilien', 'Sicilia'), ('skandinavien', 'Skandinavien', 'SCANDINAVIA'), ('somalihi', 'Somali-Halbinsel', 'SOMALI PENINSULA'), ('srilanka', 'Sri Lanka', 'SRI LANKA'), ('sumatra', 'Sumatra', 'SUMATRA'), ('taiwan', 'Taiwan', 'TAIWAN'), ('tasmanien', 'Tasmanien', 'TASMANIA'), ('yucatan', 'Yucatán (Halbinsel)', 'PEN. DE YUCATÁN')]:
        rg(i, n, 'inseln', 'island', R(rn))
    rg('apennin_hi', 'Apenninhalbinsel (Italien, Stiefel)', 'inseln', 'island', [[[8.9, 44.4], [10.3, 43.8], [11.1, 42.5], [12.3, 41.5], [13.8, 41.2], [15.0, 40.2], [15.7, 39.8], [16.0, 38.9], [15.7, 38.0], [16.6, 38.4], [17.2, 39.3], [16.6, 39.6], [17.1, 40.5], [18.5, 40.1], [17.0, 40.7], [16.0, 41.4], [15.9, 41.9], [14.1, 42.5], [13.5, 43.6], [12.5, 44.1], [12.3, 44.9], [10.5, 44.5]]])
    rg('galapagos', 'Galápagos-Inseln', 'inseln', 'island', [[[-92.0, -1.5], [-92.0, 0.5], [-90.7, 1.0], [-89.0, -0.3], [-89.2, -1.5], [-90.5, -1.4]]], ok=60, near=250)
    rg('malediven', 'Malediven', 'inseln', 'island', [[[72.6, 7.2], [73.8, 7.2], [73.9, 2.0], [73.7, -0.8], [73.0, -0.8], [72.7, 3.0]]], ok=80, near=300)
    # --- Meere und Strassen (Stecknadel im Meer)
    S = dict(ok=120, near=450)
    rg('atlantik', 'Atlantischer Ozean', 'meere', 'island', [[[-60, 55], [-20, 65], [-10, 50], [-12, 35], [-18, 15], [-12, 0], [5, -20], [8, -35], [-30, -50], [-50, -35], [-48, -5], [-60, 10], [-70, 28], [-75, 40], [-55, 48]]], **S)
    rg('pazifik', 'Pazifischer Ozean', 'meere', 'island', [[[-180, 55], [-140, 50], [-125, 35], [-100, 12], [-82, -3], [-78, -40], [-100, -58], [-180, -58]], [[145, 45], [180, 55], [180, -58], [150, -50], [160, -20], [150, -8], [130, 8], [135, 25]]], **S)
    rg('indischer', 'Indischer Ozean', 'meere', 'island', [[[45, 10], [60, 22], [75, 15], [95, 5], [105, -8], [115, -20], [110, -38], [80, -50], [40, -45], [20, -35], [35, -20], [42, -5]]], **S)
    rg('mittelmeer', 'Mittelmeer', 'meere', 'island', [[[-5.5, 36], [-1, 37], [3, 40], [9, 43.3], [15, 43.5], [19, 40], [24, 37], [28, 36.5], [35, 34.5], [35, 33], [32, 31], [25, 32], [18, 33], [10, 34.5], [8, 37]]], ok=40, near=150)
    rg('nordsee', 'Nordsee', 'meere', 'island', [[[-2, 51], [2, 51], [4, 53], [8, 55], [7, 58], [5, 62], [0, 60], [-2, 57], [-1, 54]]], ok=40, near=150)
    rg('ostsee', 'Ostsee', 'meere', 'island', [[[10.5, 54.2], [19.5, 54.4], [21.2, 57], [24.5, 58.5], [28, 59.8], [22, 60.3], [21.5, 63], [25, 65.2], [21, 65.5], [17.5, 62], [18, 59.5], [16.5, 56.5], [12.5, 55.5]]], ok=40, near=150)
    rg('schwarzes', 'Schwarzes Meer', 'meere', 'island', [[[28, 41.3], [28, 45], [33, 46], [36, 45.2], [41, 43], [41.5, 41], [35, 42], [31, 41]]], ok=40, near=150)
    rg('rotes', 'Rotes Meer', 'meere', 'island', [[[32.5, 29.8], [35, 28], [39, 22], [43, 13], [43.5, 12.7], [40, 15], [37, 20], [34, 26]]], ok=40, near=150)
    rg('persgolf', 'Persischer Golf', 'meere', 'island', [[[48, 30], [50, 30], [53, 27], [56.5, 26], [56, 24.5], [51.5, 24], [50, 26], [48, 28.5]]], ok=40, near=150)
    rg('karibik', 'Karibisches Meer', 'meere', 'island', [[[-87, 21], [-84, 22], [-76, 20], [-70, 18.5], [-63, 18], [-61, 12], [-62, 10.5], [-72, 12], [-77, 9], [-80, 9.5], [-83, 11], [-87, 16]]], ok=60, near=250)
    rg('mexgolf', 'Golf von Mexiko', 'meere', 'island', [[[-97.5, 27], [-97, 22], [-94, 18.5], [-91, 19], [-87, 21.3], [-84, 22.5], [-81.5, 25], [-83, 29.2], [-88, 30.3], [-92, 29.6], [-96, 28.5]]], ok=60, near=250)
    rg('arabmeer', 'Arabisches Meer', 'meere', 'island', [[[52, 14], [58, 24], [66, 24.5], [72, 20], [74, 12], [70, 8], [56, 6], [52, 10]]], ok=80, near=300)
    rg('kaspi', 'Kaspisches Meer', 'meere', 'island', [[[47, 45], [52, 47], [53, 40], [54, 37], [50.5, 37], [49, 40], [47.5, 43]]], ok=40, near=150)
    rg('suedchina', 'Südchinesisches Meer', 'meere', 'island', [[[108, 21], [114, 22], [120, 23], [121, 18], [119, 10], [117, 7], [110, 4], [105, 8], [103, 10], [106, 19]]], ok=60, near=250)
    pt('gibraltar', 'Strasse von Gibraltar', 'meere', 'city', -5.6, 35.97, 40, 120)
    pt('beringstr', 'Beringstrasse', 'meere', 'city', -169.0, 65.8, 100, 300)
    # --- Flüsse und Kanäle
    rv('amazonas', 'Amazonas', {'Amazonas'}, partial=True)
    _col = [l for l in river({'Colorado'}) if all(-120 < q[0] < -100 for q in l)]
    ln('colorado', 'Colorado (USA)', 'fluesse', _col, 90, partial=True)
    rv('euphrat', 'Euphrat', {'Euphrates', 'Al Furat', 'Firat'})
    rv('ganges', 'Ganges', {'Ganges'})
    rv('gelberfluss', 'Gelber Fluss (Huang He)', {'Huang'})
    rv('indus', 'Indus', {'Indus'})
    rv('kongo', 'Kongo', {'Congo'}, partial=True)
    rv('mekong', 'Mekong', {'Mekong'}, partial=True)
    rv('missouri', 'Missouri', {'Missouri'}, partial=True)
    rv('niger', 'Niger', {'Niger'})
    rv('rhone', 'Rhone', {'Rhône', 'Rhne'})
    rv('schattalarab', 'Schatt al-Arab', {'Shatt al Arab'}, tol=40)
    rv('tigris', 'Tigris', {'Tigris', 'Dicle'})
    rv('wolga', 'Wolga', {'Volga'})
    rv('jangtse', 'Jangtse', {'Yangtze', 'Chang Jiang'}, partial=True)
    rv('dnepr', 'Dnepr (Dnjepr)', {'Dnepre', 'Dnipro'})
    rv('sueskanal', 'Sueskanal', {'Suez Canal'}, tol=30)
    rv('panamakanal', 'Panamakanal', {'Panama Canal'}, tol=30)
    # --- Gebirge und Berge
    for i, n, rn in [('apennin', 'Apennin', 'APPENNINI'), ('appalachen', 'Appalachen', 'APPALACHIAN MTS.'), ('atlas', 'Atlas-Gebirge', 'ATLAS MOUNTAINS'), ('himalaya', 'Himalaya', 'HIMALAYAS'), ('kaukasus', 'Kaukasus', 'CAUCASUS MTS.'), ('pyrenaeen', 'Pyrenäen', 'PYRENEES'), ('rocky', 'Rocky Mountains', 'ROCKY MOUNTAINS'), ('ural', 'Ural', 'URAL MOUNTAINS')]:
        rg(i, n, 'gebirge', 'area', R(rn))
    pt('montblanc', 'Mont Blanc', 'gebirge', 'city', 6.8644, 45.8326, 15, 50)
    pt('everest', 'Mount Everest', 'rekorde', 'city', 86.925, 27.9881, 30, 100)
    pt('denali', 'Denali (Mt. McKinley)', 'gebirge', 'city', -151.0063, 63.0695, 30, 100)
    # --- Städte weltweit
    C = [('peking', 'Peking', 116.407, 39.904), ('dhaka', 'Dhaka', 90.4125, 23.8103), ('jerusalem', 'Jerusalem', 35.2137, 31.7683), ('kapstadt', 'Kapstadt', 18.4241, -33.9249), ('lagos', 'Lagos', 3.3792, 6.5244), ('london', 'London', -0.1276, 51.5074), ('losangeles', 'Los Angeles', -118.2437, 34.0522), ('mekka', 'Mekka', 39.8579, 21.3891), ('moskau', 'Moskau', 37.6173, 55.7558), ('mumbai', 'Mumbai', 72.8777, 19.076), ('paris', 'Paris', 2.3522, 48.8566), ('saopaulo', 'São Paulo', -46.6333, -23.5505), ('washington', 'Washington D.C.', -77.0369, 38.9072),
         ('istanbul', 'Istanbul', 28.9784, 41.0082), ('singapur', 'Singapur', 103.8198, 1.3521), ('sydney', 'Sydney', 151.2093, -33.8688), ('buenosaires', 'Buenos Aires', -58.3816, -34.6037), ('rio', 'Rio de Janeiro', -43.1729, -22.9068), ('mexikostadt', 'Mexiko-Stadt', -99.1332, 19.4326), ('nairobi', 'Nairobi', 36.8219, -1.2921), ('neudelhi', 'Neu-Delhi', 77.209, 28.6139), ('dubai_stadt', 'Dubai (Stadt)', 55.2708, 25.2048), ('rom', 'Rom', 12.4964, 41.9028), ('berlin', 'Berlin', 13.405, 52.52), ('wien', 'Wien', 16.3738, 48.2082), ('madrid', 'Madrid', -3.7038, 40.4168), ('newyork', 'New York', -74.006, 40.7128), ('shanghai', 'Shanghai', 121.4737, 31.2304), ('seoul', 'Seoul', 126.978, 37.5665), ('bangkok', 'Bangkok', 100.5018, 13.7563), ('jakarta', 'Jakarta', 106.8456, -6.2088), ('lima', 'Lima', -77.0428, -12.0464), ('bogota', 'Bogotá', -74.0721, 4.711), ('johannesburg', 'Johannesburg', 28.0473, -26.2041), ('kinshasa', 'Kinshasa', 15.2663, -4.4419), ('teheran', 'Teheran', 51.389, 35.6892), ('bagdad', 'Bagdad', 44.3661, 33.3152), ('kiew', 'Kiew', 30.5234, 50.4501), ('athen', 'Athen', 23.7275, 37.9838), ('lissabon', 'Lissabon', -9.1393, 38.7223), ('bruessel', 'Brüssel', 4.3517, 50.8503), ('amsterdam', 'Amsterdam', 4.9041, 52.3676), ('oslo', 'Oslo', 10.7522, 59.9139), ('reykjavik', 'Reykjavik', -21.8174, 64.1265), ('toronto', 'Toronto', -79.3832, 43.6532), ('vancouver', 'Vancouver', -123.1207, 49.2827), ('canberra', 'Canberra', 149.13, -35.2809), ('ulaanbaatar', 'Ulaanbaatar', 106.9057, 47.8864)]
    for i, n, lo, la in C: pt(i, n, 'staedte', 'city', lo, la)
    # --- Schweiz (enge Toleranzen)
    CH = [('zuerich', 'Zürich', 8.5417, 47.3769), ('basel', 'Basel', 7.5886, 47.5596), ('genf', 'Genf', 6.1432, 46.2044), ('lausanne', 'Lausanne', 6.6323, 46.5197), ('luzern', 'Luzern', 8.3093, 47.0502), ('stgallen', 'St. Gallen', 9.3767, 47.4245), ('lugano', 'Lugano', 8.9511, 46.0037), ('chur', 'Chur', 9.5329, 46.8499), ('biel', 'Biel/Bienne', 7.2476, 47.1368), ('thun', 'Thun', 7.6282, 46.758), ('winterthur', 'Winterthur', 8.7241, 47.5001), ('freiburg', 'Freiburg (Fribourg)', 7.1613, 46.8065), ('neuenburg', 'Neuenburg', 6.9319, 46.9896), ('sitten', 'Sitten (Sion)', 7.3594, 46.2293), ('schaffhausen', 'Schaffhausen', 8.6339, 47.6973), ('bellinzona', 'Bellinzona', 9.0243, 46.1946), ('laupen', 'Laupen', 7.2418, 46.9035), ('solothurn', 'Solothurn', 7.5372, 47.2088), ('aarau', 'Aarau', 8.0443, 47.3925), ('frauenfeld', 'Frauenfeld', 8.8987, 47.5535), ('zug', 'Zug', 8.5171, 47.1662), ('davos', 'Davos', 9.8369, 46.8027), ('interlaken', 'Interlaken', 7.8632, 46.6863)]
    for i, n, lo, la in CH: pt('ch_' + i, n, 'schweiz', 'city', lo, la, 10, 30)
    for i, n, lo, la in [('matterhorn', 'Matterhorn', 7.6586, 45.9763), ('jungfrau', 'Jungfrau', 7.9625, 46.5368), ('eiger', 'Eiger', 8.0053, 46.5775), ('moench', 'Mönch', 7.9972, 46.5586), ('dufour', 'Dufourspitze', 7.8667, 45.9369), ('schilthorn', 'Schilthorn', 7.8353, 46.5589), ('jungfraujoch', 'Jungfraujoch', 7.9853, 46.5474)]:
        pt('ch_' + i, n, 'schweiz', 'city', lo, la, 4, 12)
    for i, n, lo, la, ok in [('genfersee', 'Genfersee', 6.55, 46.45, 25), ('bodensee', 'Bodensee', 9.4, 47.55, 20), ('neuenburgersee', 'Neuenburgersee', 6.85, 46.9, 15), ('bielersee', 'Bielersee', 7.1, 47.08, 8), ('murtensee', 'Murtensee', 7.08, 46.93, 5), ('thunersee', 'Thunersee', 7.72, 46.7, 8), ('brienzersee', 'Brienzersee', 7.97, 46.73, 7), ('vierwaldst', 'Vierwaldstättersee', 8.45, 46.98, 12), ('zuerichsee', 'Zürichsee', 8.7, 47.25, 12), ('maggiore', 'Lago Maggiore', 8.65, 46.1, 15), ('luganersee', 'Luganersee', 8.97, 46.0, 8), ('walensee', 'Walensee', 9.2, 47.12, 7), ('zugersee', 'Zugersee', 8.48, 47.13, 5)]:
        pt('ch_' + i, n, 'schweiz', 'city', lo, la, ok, ok * 3)
    ln('ch_aare', 'Aare', 'fluesse', [[[8.2, 46.57], [8.19, 46.73], [7.86, 46.69], [7.63, 46.76], [7.45, 46.95], [7.37, 47.14], [7.54, 47.21], [8.05, 47.39], [8.2, 47.48], [8.22, 47.6]]], 20)
    objs[-1]['layer'] = 'schweiz'
    ln('ch_reuss', 'Reuss', 'fluesse', [[[8.6, 46.63], [8.6, 46.7], [8.62, 46.88], [8.31, 47.05], [8.34, 47.35], [8.22, 47.48]]], 20); objs[-1]['layer'] = 'schweiz'
    ln('ch_limmat', 'Limmat', 'fluesse', [[[8.54, 47.37], [8.3, 47.47], [8.2, 47.48]]], 15); objs[-1]['layer'] = 'schweiz'
    rv('ch_inn', 'Inn', {'Inn'}, tol=30); objs[-1]['layer'] = 'schweiz'
    rv('ch_ticino', 'Ticino', {'Ticino'}, tol=25); objs[-1]['layer'] = 'schweiz'
    rv('ch_saane', 'Saane (Sarine)', {'Sane'}, tol=25, partial=True); objs[-1]['layer'] = 'schweiz'
    objs[-1]['ref']['lines'] = [[[7.35, 46.35], [7.28, 46.6], [7.16, 46.8], [7.24, 46.9], [7.3, 47.0]]]
    for i, n, lo, la, ok in [('bundeshaus', 'Bundeshaus (Bern)', 7.4442, 46.9466, 1.5), ('kapellbruecke', 'Kapellbrücke Luzern', 8.3072, 47.0516, 1.5), ('grandedixence', 'Staumauer Grande Dixence', 7.4025, 46.0817, 4), ('zytglogge', 'Zytglogge (Bern)', 7.4478, 46.948, 1.5)]:
        pt('ch_' + i, n, 'schweiz', 'city', lo, la, ok, max(6, ok * 4))
    rg('ch_mittelland', 'Mittelland (Schweiz)', 'schweiz', 'area', [[[6.15, 46.2], [6.6, 46.6], [7.0, 46.95], [7.5, 47.25], [8.0, 47.5], [8.7, 47.6], [9.5, 47.55], [9.4, 47.3], [8.8, 47.05], [8.2, 46.9], [7.6, 46.7], [7.0, 46.45], [6.5, 46.35]]])
    rg('ch_jura', 'Jura', 'schweiz', 'area', [[[5.95, 46.25], [6.3, 46.6], [6.9, 47.0], [7.4, 47.3], [7.9, 47.5], [8.4, 47.55], [8.2, 47.35], [7.7, 47.1], [7.1, 46.75], [6.5, 46.4], [6.0, 46.2]]])
    # --- Bauwerke weltweit (neu)
    for i, n, lo, la, ok in [('stonehenge', 'Stonehenge', -1.8262, 51.1789, 10), ('machupicchu', 'Machu Picchu', -72.545, -13.1631, 15), ('chichen', 'Chichén Itzá', -88.5678, 20.6843, 15), ('mauer', 'Chinesische Mauer (Abschnitt Badaling)', 116.0184, 40.3597, 60), ('akropolis', 'Akropolis (Athen)', 23.7257, 37.9715, 3), ('sagrada', 'Sagrada Família (Barcelona)', 2.1744, 41.4036, 3), ('freiheit', 'Freiheitsstatue (New York)', -74.0445, 40.6892, 3), ('bigben', 'Big Ben (London)', -0.1246, 51.5007, 2), ('dreischluchten', 'Drei-Schluchten-Damm', 111.0033, 30.8231, 25), ('brandenburger', 'Brandenburger Tor (Berlin)', 13.3777, 52.5163, 2), ('empire', 'Empire State Building (New York)', -73.9857, 40.7484, 2), ('petersdom', 'Petersdom (Vatikan)', 12.4534, 41.9022, 2), ('notredame', 'Notre-Dame (Paris)', 2.3499, 48.853, 2), ('pantheon', 'Pantheon (Rom)', 12.4769, 41.8986, 2), ('hagia', 'Hagia Sophia (Istanbul)', 28.98, 41.0086, 2), ('rushmore', 'Mount Rushmore', -103.4591, 43.8791, 15)]:
        pt(i, n, 'bauwerke', 'city', lo, la, ok, max(10, ok * 4))
    # --- Vulkane
    for i, n, lo, la, ok in [('vesuv', 'Vesuv', 14.426, 40.8219, 20), ('aetna', 'Ätna', 14.9934, 37.751, 20), ('stromboli', 'Stromboli', 15.2113, 38.789, 15), ('fuji', 'Fuji', 138.7274, 35.3606, 25), ('krakatau', 'Krakatau', 105.4233, -6.1021, 40), ('sthelens', 'Mount St. Helens', -122.1944, 46.1914, 25), ('pinatubo', 'Pinatubo', 120.35, 15.13, 30), ('eyjafjall', 'Eyjafjallajökull', -19.6333, 63.6314, 25), ('popocatepetl', 'Popocatépetl', -98.6228, 19.0225, 25), ('maunaloa', 'Mauna Loa', -155.6054, 19.4756, 40), ('yellowstone', 'Yellowstone-Caldera', -110.67, 44.43, 50)]:
        pt(i, n, 'vulkane', 'city', lo, la, ok, ok * 4)
    # --- Naturwunder
    for i, n, lo, la, ok in [('grandcanyon', 'Grand Canyon', -112.1129, 36.1069, 60), ('uluru', 'Uluru', 131.0369, -25.3444, 25), ('totesmeer', 'Totes Meer', 35.5, 31.5, 40), ('baikal', 'Baikalsee', 108.0, 53.5, 120), ('riff', 'Great Barrier Reef', 147.7, -18.3, 350), ('titicaca', 'Titicacasee', -69.35, -15.9, 60), ('victoriasee', 'Victoriasee', 33.0, -1.0, 150), ('kilimandscharo', 'Kilimandscharo', 37.3556, -3.0674, 30), ('uyuni', 'Salar de Uyuni', -67.5, -20.2, 80), ('okavango', 'Okavango-Delta', 22.9, -19.3, 100)]:
        pt(i, n, 'naturwunder', 'city', lo, la, ok, ok * 3)

    # --- Rekorde der Erde (nur Orte, Zahlen und Kurztexte erst nach Wikipedia-Prüfung)
    for i, n, lo, la, ok in [('maunakea', 'Mauna Kea (Hawaii)', -155.4681, 19.8206, 30), ('chimborazo', 'Chimborazo', -78.8175, -1.4692, 30), ('k2', 'K2', 76.5133, 35.8825, 30), ('aconcagua', 'Aconcagua', -70.0109, -32.6532, 30), ('marianen', 'Marianengraben (tiefste Stelle des Meeres)', 142.2, 11.37, 150), ('deathvalley', 'Death Valley (Badwater)', -116.85, 36.3, 60), ('wostok', 'Wostok-Station (Antarktis)', 106.87, -78.46, 150), ('mawsynram', 'Mawsynram (Indien)', 91.58, 25.3, 40), ('vatikan', 'Vatikanstadt', 12.4534, 41.9029, 5), ('rinconada', 'La Rinconada (Peru)', -69.45, -14.63, 30), ('ushuaia', 'Ushuaia (Argentinien)', -68.3, -54.8, 25), ('longyearbyen', 'Longyearbyen (Spitzbergen)', 15.63, 78.22, 40)]:
        pt(i, n, 'rekorde', 'city', lo, la, ok, max(10, ok * 4))
