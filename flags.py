"""Host/offering-country flag for every opportunity.

flag_for(row) -> (host_country_label, flag_emoji)
- country field set: flags for every named country in it (semicolon lists
  show several flags); Multiple/Europe/Africa/worldwide -> 🌍 / 🇪🇺.
- country blank: NAME_HOST maps the scheme to its offering/host country.
- unknown: 🌍.
"""
COUNTRY_FLAGS = {
 'Kenya':'🇰🇪','Uganda':'🇺🇬','Tanzania':'🇹🇿','Rwanda':'🇷🇼','Ethiopia':'🇪🇹',
 'Burundi':'🇧🇮','South Sudan':'🇸🇸','Somalia':'🇸🇴','Nigeria':'🇳🇬','South Africa':'🇿🇦',
 'Malawi':'🇲🇼','Zambia':'🇿🇲',"Côte d'Ivoire":'🇨🇮','Egypt':'🇪🇬','Ghana':'🇬🇭',
 'United Kingdom':'🇬🇧','Ireland':'🇮🇪','France':'🇫🇷','Germany':'🇩🇪','Netherlands':'🇳🇱',
 'Belgium':'🇧🇪','Switzerland':'🇨🇭','Austria':'🇦🇹','Italy':'🇮🇹','Spain':'🇪🇸',
 'Portugal':'🇵🇹','Sweden':'🇸🇪','Norway':'🇳🇴','Denmark':'🇩🇰','Finland':'🇫🇮',
 'Poland':'🇵🇱','Czech Republic':'🇨🇿','Czechia':'🇨🇿','Slovakia':'🇸🇰','Hungary':'🇭🇺',
 'Romania':'🇷🇴','Greece':'🇬🇷','Türkiye':'🇹🇷','Turkey':'🇹🇷','Russia':'🇷🇺',
 'United States':'🇺🇸','USA':'🇺🇸','Canada':'🇨🇦','Mexico':'🇲🇽','Brazil':'🇧🇷',
 'Japan':'🇯🇵','China':'🇨🇳','South Korea':'🇰🇷','Korea':'🇰🇷','Taiwan':'🇹🇼',
 'Hong Kong':'🇭🇰','Singapore':'🇸🇬','India':'🇮🇳','Indonesia':'🇮🇩','Malaysia':'🇲🇾',
 'Brunei':'🇧🇳','Thailand':'🇹🇭','Vietnam':'🇻🇳','Philippines':'🇵🇭',
 'Saudi Arabia':'🇸🇦','United Arab Emirates':'🇦🇪','Qatar':'🇶🇦','Israel':'🇮🇱',
 'Australia':'🇦🇺','New Zealand':'🇳🇿',
}
# Schemes whose country field is blank: offering/host country.
NAME_HOST = {
 'AAUW International Fellowships':'United States',
 'AERC Collaborative Programmes':'Multiple African countries',
 'Africa Oxford Initiative (AfOx)':'United Kingdom',
 'Africa Research Excellence Fund (AREF)':'United Kingdom',
 'African Institute for Mathematical Sciences (AIMS)':'Multiple African countries',
 'Aga Khan Foundation International Scholarship':'Multiple countries',
 'American University Emerging Global Leader':'United States',
 'Amsterdam Merit Scholarship':'Netherlands',
 'ANSO Scholarship for Young Talents':'China',
 'ANU Scholarships':'Australia',
 'ARES Scholarships':'Belgium',
 'Australia Awards':'Australia',
 'AWARD Fellowships':'Kenya',
 'Bocconi International Awards':'Italy',
 'Cambridge Trust Scholarships':'United Kingdom',
 'CampusBourses – Scholarship Directory':'France',
 'CARTA PhD Fellowships':'Multiple African countries',
 'Chevening Scholarships':'United Kingdom',
 'Chinese Government Scholarship (CSC)':'China',
 'Clarendon Fund (Oxford)':'United Kingdom',
 'Commonwealth Distance Learning Scholarships':'United Kingdom',
 "Commonwealth Master's & PhD Scholarships":'United Kingdom',
 'Commonwealth Shared Scholarships':'United Kingdom',
 'Czech Government Scholarships':'Czech Republic',
 'DAAD Scholarships (incl. EPOS)':'Germany',
 'Deutschlandstipendium':'Germany',
 'Eiffel Excellence Scholarship':'France',
 'EPFL Excellence Fellowships':'Switzerland',
 "Erasmus Mundus Joint Master's":'European Union',
 'Erasmus+ International Credit Mobility':'European Union',
 'ETH Zurich Excellence Scholarship (ESOP)':'Switzerland',
 'EURAXESS – Researchers in Motion':'European Union',
 'Fogarty International Center (NIH)':'United States',
 'Friedrich Ebert Foundation Scholarships':'Germany',
 'Fulbright Foreign Student Program':'United States',
 'Fully funded US PhDs (assistantships)':'United States',
 'Gates Cambridge Scholarship':'United Kingdom',
 'Gates Foundation – Grand Challenges':'Multiple countries',
 'Geneva Graduate Institute Scholarships':'Switzerland',
 'Global Health EDCTP3 Fellowships':'European Union',
 'Global Korea Scholarship (GKS)':'South Korea',
 'Government of Ireland International Education Scholarships':'Ireland',
 'GREAT Scholarships':'United Kingdom',
 'Hamad Bin Khalifa University (HBKU)':'Qatar',
 'Heinrich Böll Foundation Scholarships':'Germany',
 'Hong Kong PhD Fellowship Scheme':'Hong Kong',
 'Hubert H. Humphrey Fellowship':'United States',
 'Humboldt Research Fellowship':'Germany',
 'IAEA Marie Skłodowska-Curie Fellowships':'Austria',
 'ICCR Scholarships (India)':'India',
 'ICGEB Fellowships':'Italy',
 'ICTP Programmes (Trieste, Italy)':'Italy',
 'IDRC Research Awards':'Canada',
 'IHE Delft Fellowships':'Netherlands',
 "Imperial College President's PhD Scholarships":'United Kingdom',
 'Institut Pasteur International PhD Programme':'France',
 'Institute of Tropical Medicine Antwerp':'Belgium',
 'Intra-Africa Academic Mobility Scheme':'Multiple African countries',
 'Invest Your Talent in Italy':'Italy',
 'Ireland Fellows Programme – Africa':'Ireland',
 'Islamic Development Bank Scholarship Programme':'Saudi Arabia',
 'Italian Government (MAECI) Scholarships':'Italy',
 'JASSO Scholarships':'Japan',
 'JICA Africa Programmes (ABE Initiative)':'Japan',
 'Joint Japan/World Bank Graduate Scholarship':'Multiple countries',
 'JSPS Postdoctoral Fellowships':'Japan',
 'KAAD Scholarships':'Germany',
 'KAIST International Scholarships':'South Korea',
 'KAUST Fellowship':'Saudi Arabia',
 'Khalifa University Scholarships':'United Arab Emirates',
 'Knight-Hennessy Scholars':'United States',
 'KOICA Scholarship Programme':'South Korea',
 'Konrad-Adenauer-Stiftung Scholarships':'Germany',
 'L\'Oréal–UNESCO For Women in Science':'France',
 'Leiden University Excellence Scholarship (LExS)':'Netherlands',
 'Lester B. Pearson Scholarship (U of Toronto)':'Canada',
 'LSHTM Scholarships':'United Kingdom',
 'Lund University Global Scholarship':'Sweden',
 'Manaaki New Zealand Scholarships':'New Zealand',
 'Mandela Washington Fellowship (YALI)':'United States',
 'Marie Skłodowska-Curie Actions (MSCA)':'European Union',
 'Mastercard Foundation Scholars Program':'Multiple countries',
 'Max Planck IMPRS PhD Programmes':'Germany',
 'Melbourne Research Scholarship':'Australia',
 'Mexican Government Scholarships (AMEXCID)':'Mexico',
 'MEXT Japanese Government Scholarship':'Japan',
 'Mo Ibrahim Foundation Leadership Fellowships':'Multiple African countries',
 'National Research Foundation (South Africa)':'South Africa',
 'NAWA – Ignacy Łukasiewicz Scholarship (Poland)':'Poland',
 'NL Scholarship':'Netherlands',
 'NUS Research Scholarship':'Singapore',
 'Obama Foundation Scholars':'United States',
 'OeAD Grants Database (Austria)':'Austria',
 'Okinawa Institute of Science & Technology (OIST)':'Japan',
 'OPEC Fund Scholarship':'Austria',
 'Pan African University (African Union)':'Multiple African countries',
 'PASET – Regional Scholarship & Innovation Fund (RSIF)':'Multiple African countries',
 'PEC-PG Brazil (CAPES)':'Brazil',
 'Radboud Scholarship Programme':'Netherlands',
 'Reach Oxford Scholarship':'United Kingdom',
 'Regional Right-to-Study (DSU) Grants':'Italy',
 'Research Training Program (RTP)':'Australia',
 'Rhodes Scholarship':'United Kingdom',
 'Romanian Government Scholarships':'Romania',
 'Rotary Global Grant Scholarships':'Multiple countries',
 'Rotary Peace Fellowships':'Multiple countries',
 'RUFORUM Scholarships':'Multiple African countries',
 'Schwarzman Scholars':'China',
 'Science for Africa Foundation':'Kenya',
 'Seoul National University Scholarships':'South Korea',
 'Singapore International Graduate Award (SINGA)':'Singapore',
 'Slovak National Scholarship Programme':'Slovakia',
 'Stipendium Hungaricum':'Hungary',
 'Study in Finland Scholarships':'Finland',
 'Study in Saudi – Government Scholarships':'Saudi Arabia',
 'Swiss Government Excellence Scholarships':'Switzerland',
 'Taiwan ICDF Scholarships':'Taiwan',
 'Taiwan Scholarship (MOE)':'Taiwan',
 'Trudeau Foundation Doctoral Scholarships':'Canada',
 'TWAS Fellowships (incl. CAS-TWAS)':'Italy',
 'Türkiye Bursları':'Türkiye',
 'UBC International Scholars':'Canada',
 'University of Auckland Doctoral Scholarships':'New Zealand',
 'University of Edinburgh Scholarships':'United Kingdom',
 'University of Padova Excellence Scholarships':'Italy',
 'University of Queensland Research Scholarships':'Australia',
 'University of Sydney Scholarships':'Australia',
 'University of Westminster Full International Scholarships':'United Kingdom',
 "Université Paris-Saclay International Master's Scholarships":'France',
 'Uppsala University Global Scholarships':'Sweden',
 'Utrecht Excellence Scholarship':'Netherlands',
 'VLIR-UOS Scholarships':'Belgium',
 'Wageningen University Scholarships':'Netherlands',
 'Weidenfeld-Hoffmann Scholarships':'United Kingdom',
 'Wellcome Funding Schemes':'United Kingdom',
 'WHO/TDR Postgraduate Training Scheme':'Switzerland',
 'Yale World Fellows':'United States',
 'Yenching Academy of Peking University':'China',
 'Émile Boutmy Scholarship (Sciences Po)':'France',
}

def flag_for(row):
    country = (row.get('country') or '').strip()
    if not country:
        host = NAME_HOST.get(row.get('name',''), '')
        if not host:
            return 'Multiple / see official site', '🌍'
        country = host
    if country == 'European Union':
        return country, '🇪🇺'
    # Named countries, in order of appearance, de-duplicated.
    hits = []
    for name, flag in COUNTRY_FLAGS.items():
        i = country.find(name)
        if i >= 0 and flag not in [f for _, f in hits]:
            # 'Korea' inside 'South Korea' / 'USA' aliases: keep longest only
            hits.append((i, flag))
    hits.sort()
    flags = [f for _, f in hits]
    low = country.lower()
    if 'european union' in low or 'eu member' in low or 'eu locations' in low:
        if '🇪🇺' not in flags: flags.append('🇪🇺')
    elif 'europe' in low and not flags:
        flags.append('🇪🇺')
    if any(w in low for w in ('multiple','worldwide','field offices','abroad',
                              'africa','commonwealth','oas','asia-pacific',
                              'low- and middle','centres of excellence','virtual','esa sites')):
        if not flags:
            flags = ['🌍']
        elif any(w in low for w in ('multiple','worldwide','abroad')) and '🌍' not in flags and len(flags) == 1 and ';' not in country:
            flags.append('🌍')
    return country, ''.join(flags) if flags else '🌍'

ISO={'Kenya':'KE','Uganda':'UG','Tanzania':'TZ','Rwanda':'RW','Ethiopia':'ET','Burundi':'BI','South Sudan':'SS','Somalia':'SO','Nigeria':'NG','South Africa':'ZA','Malawi':'MW','Zambia':'ZM',"Côte d'Ivoire":'CI','Egypt':'EG','Ghana':'GH','United Kingdom':'GB','Ireland':'IE','France':'FR','Germany':'DE','Netherlands':'NL','Belgium':'BE','Switzerland':'CH','Austria':'AT','Italy':'IT','Spain':'ES','Portugal':'PT','Sweden':'SE','Norway':'NO','Denmark':'DK','Finland':'FI','Poland':'PL','Czech Republic':'CZ','Czechia':'CZ','Slovakia':'SK','Hungary':'HU','Romania':'RO','Greece':'GR','Türkiye':'TR','Turkey':'TR','Russia':'RU','United States':'US','USA':'US','Canada':'CA','Mexico':'MX','Brazil':'BR','Japan':'JP','China':'CN','South Korea':'KR','Korea':'KR','Taiwan':'TW','Hong Kong':'HK','Singapore':'SG','India':'IN','Indonesia':'ID','Malaysia':'MY','Brunei':'BN','Thailand':'TH','Vietnam':'VN','Philippines':'PH','Saudi Arabia':'SA','United Arab Emirates':'AE','Qatar':'QA','Israel':'IL','Australia':'AU','New Zealand':'NZ','European Union':'EU'}
# Simplified self-hosted SVG flags (recognisable at card size): (orientation, colours, emblem)
FLAG_ART={
'KE':('h',['#000','#b00','#060'],'shield'),'UG':('h',['#000','#fd0','#b00','#000','#fd0','#b00'],'circle'),'TZ':('diag',['#1a3','#00c','#000','#fd0'],None),'RW':('h',['#29c','#29c','#fd0','#093'],None),'ET':('h',['#093','#fd0','#d00'],'circle'),'BI':('x',['#d00','#093','#fff'],None),'SS':('h',['#000','#d00','#060'],'tri'),'SO':('solid',['#59c'],'star'),'NG':('v',['#078','#fff','#078'],None),'ZA':('h',['#d00','#fff','#00c'],'tri'),'MW':('h',['#000','#d00','#093'],None),'ZM':('solid',['#093'],'bars'),'CI':('v',['#f80','#fff','#093'],None),'EG':('h',['#d00','#fff','#000'],None),'GH':('h',['#d00','#fd0','#093'],'star'),
'GB':('cross',['#012169','#fff','#c8102e'],None),'IE':('v',['#169b62','#fff','#f80'],None),'FR':('v',['#0055a4','#fff','#ef4135'],None),'DE':('h',['#000','#d00','#fd0'],None),'NL':('h',['#ae1c28','#fff','#21468b'],None),'BE':('v',['#000','#fd0','#d00'],None),'CH':('solid',['#d00'],'plus'),'AT':('h',['#d00','#fff','#d00'],None),'IT':('v',['#093','#fff','#d00'],None),'ES':('h',['#aa151b','#f1bf00','#aa151b'],None),'PT':('v',['#060','#d00'],None),'SE':('nordic',['#06c','#fd0'],None),'NO':('nordic',['#ba0c2f','#fff','#00205b'],None),'DK':('nordic',['#c8102e','#fff'],None),'FI':('nordic',['#fff','#002f6c'],None),'PL':('h',['#fff','#d00'],None),'CZ':('h',['#fff','#d7141a'],'tri'),'SK':('h',['#fff','#0b4ea2','#ee1c25'],None),'HU':('h',['#d00','#fff','#060'],None),'RO':('v',['#002b7f','#fcd116','#ce1126'],None),'GR':('h',['#0d5eaf','#fff','#0d5eaf','#fff','#0d5eaf'],'canton'),'TR':('solid',['#e30a17'],'crescent'),'RU':('h',['#fff','#0039a6','#d52b1e'],None),
'US':('h',['#b22234','#fff','#b22234','#fff','#b22234'],'canton'),'CA':('v',['#d00','#fff','#d00'],'leaf'),'MX':('v',['#060','#fff','#d00'],'circle'),'BR':('solid',['#093'],'diamond'),'JP':('solid',['#fff'],'disc'),'CN':('solid',['#de2910'],'star'),'KR':('solid',['#fff'],'taegeuk'),'TW':('solid',['#d00'],'canton'),'HK':('solid',['#d00'],'flower'),'SG':('h',['#ef3340','#fff'],None),'IN':('h',['#f93','#fff','#138808'],'circle'),'ID':('h',['#d00','#fff'],None),'MY':('h',['#cc0001','#fff','#cc0001','#fff'],'canton'),'BN':('diag',['#fd0','#fff','#000'],None),'TH':('h',['#a51931','#fff','#2d2a4a','#fff','#a51931'],None),'VN':('solid',['#da251d'],'star'),'PH':('h',['#0038a8','#ce1126'],'tri'),
'SA':('solid',['#165d31'],'script'),'AE':('h',['#060','#fff','#000'],'tri'),'QA':('v',['#fff','#8a1538'],None),'IL':('h',['#fff','#0038b8','#fff'],'star'),'AU':('solid',['#00247d'],'stars'),'NZ':('solid',['#00247d'],'stars'),'EU':('solid',['#039'],'stars'),'XX':('solid',['#0b1f4a'],'globe')}
def host_codes(host):
    hits=[]
    for name,code in ISO.items():
        i=host.find(name)
        if i>=0 and code not in [c for _,c in hits]: hits.append((i,code))
    # Korea alias inside South Korea already deduped by code; EU wording
    low=host.lower()
    if ('eu member' in low or 'eu locations' in low or 'european union' in low) and 'EU' not in [c for _,c in hits]: hits.append((999,'EU'))
    return [c for _,c in sorted(hits)]
def flag_svg(code):
    kind,cols,emb=FLAG_ART.get(code,FLAG_ART['XX']); W,H=60,40; p=[]
    if kind=='h':
        n=len(cols)
        for i,c in enumerate(cols): p.append(f'<rect y="{H*i/n:.1f}" width="{W}" height="{H/n+.6:.1f}" fill="{c}"/>')
    elif kind=='v':
        # PT/QA unequal handled approximately equal thirds/halves
        n=len(cols)
        for i,c in enumerate(cols): p.append(f'<rect x="{W*i/n:.1f}" width="{W/n+.6:.1f}" height="{H}" fill="{c}"/>')
    elif kind in ('solid','diag','x','cross','nordic'):
        p.append(f'<rect width="{W}" height="{H}" fill="{cols[0]}"/>')
        if kind=='diag': p.append(f'<path d="M0 {H} L{W} 0 L{W} 8 L8 {H} Z" fill="{cols[2] if len(cols)>2 else "#000"}"/>')
        if kind=='x': p.append(f'<path d="M0 0 L{W} {H} M{W} 0 L0 {H}" stroke="{cols[2]}" stroke-width="7"/>')
        if kind=='cross': p.append(f'<path d="M0 0 L{W} {H} M{W} 0 L0 {H}" stroke="{cols[1]}" stroke-width="8"/><path d="M{W/2} 0 V{H} M0 {H/2} H{W}" stroke="{cols[1]}" stroke-width="13"/><path d="M{W/2} 0 V{H} M0 {H/2} H{W}" stroke="{cols[2]}" stroke-width="7"/>')
        if kind=='nordic':
            if len(cols)>2: p.append(f'<path d="M18 0 V{H} M0 {H/2} H{W}" stroke="{cols[1]}" stroke-width="11"/>')
            p.append(f'<path d="M18 0 V{H} M0 {H/2} H{W}" stroke="{cols[-1]}" stroke-width="6"/>')
    if emb=='tri': p.append(f'<path d="M0 0 L24 {H/2} L0 {H} Z" fill="#000" opacity=".75"/>')
    if emb=='canton': p.append(f'<rect width="26" height="20" fill="#012169"/><circle cx="13" cy="10" r="4" fill="#fff"/>')
    if emb in ('circle','disc'): p.append(f'<circle cx="30" cy="20" r="7" fill="{"#bc002d" if code=="JP" else "#fff"}" opacity=".95"/>')
    if emb=='star': p.append('<path d="M30 11l2.8 5.7 6.2.9-4.5 4.4 1.1 6.2L30 25.3l-5.6 2.9 1.1-6.2L21 17.6l6.2-.9z" fill="#fd0"/>')
    if emb=='plus': p.append('<path d="M26 10h8v6h6v8h-6v6h-8v-6h-6v-8h6z" fill="#fff"/>')
    if emb=='shield': p.append('<ellipse cx="30" cy="20" rx="6" ry="11" fill="#b00" stroke="#fff" stroke-width="2"/>')
    if emb=='crescent': p.append('<circle cx="27" cy="20" r="9" fill="#fff"/><circle cx="30" cy="20" r="7.5" fill="#e30a17"/>')
    if emb=='diamond': p.append('<path d="M30 5 L52 20 L30 35 L8 20Z" fill="#fd0"/><circle cx="30" cy="20" r="7" fill="#002776"/>')
    if emb=='taegeuk': p.append('<circle cx="30" cy="20" r="9" fill="#cd2e3a"/><path d="M21 20a9 9 0 0 0 18 0 4.5 4.5 0 0 1-9 0 4.5 4.5 0 0 0-9 0" fill="#0047a0"/>')
    if emb=='leaf': p.append('<path d="M30 8l3 7 6-2-3 6 5 3-7 1 1 7h-10l1-7-7-1 5-3-3-6 6 2z" fill="#d00"/>')
    if emb in ('stars','globe','flower','script','bars'):
        for x,y in [(15,12),(30,9),(45,12),(22,26),(38,26)]: p.append(f'<circle cx="{x}" cy="{y}" r="2.4" fill="#fd0"/>')
        if emb=='globe': p.append('<circle cx="30" cy="20" r="12" fill="none" stroke="#c9a227" stroke-width="2"/><path d="M18 20h24M30 8c6 7 6 17 0 24M30 8c-6 7-6 17 0 24" stroke="#c9a227" fill="none"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{code} flag">' + ''.join(p) + '</svg>\n'
def write_flag_svgs(directory,codes):
    import os; os.makedirs(directory,exist_ok=True)
    for c in sorted(set(codes)|{'XX'}): open(f'{directory}/{c.lower()}.svg','w').write(flag_svg(c))
def enrich(row):
    host,_emoji=flag_for(row); codes=host_codes(host)
    row['host_country']=host; row['host_country_codes']=codes
    row['host_flag_svgs']=[f'flags/{c.lower()}.svg' for c in codes] or ['flags/xx.svg']
    row.pop('country_flag',None)
    text=' '.join(str(row.get(k,'')) for k in ('name','description','levels','country')).lower()
    if row.get('kenya') or host=='Kenya':
        row['eligible_country_codes']=['KE']; row['eligibility_scope']='kenya_confirmed'
    elif any(w in text for w in ('african','africa','sub-saharan')):
        row['eligible_country_codes']=[]; row['eligibility_scope']='africa'
    elif any(w in text for w in ('international students','any nationality','worldwide','global')):
        row['eligible_country_codes']=[]; row['eligibility_scope']='global'
    else:
        row['eligible_country_codes']=[]; row['eligibility_scope']='unknown_check_official'
    return row
