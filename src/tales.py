# Dòng sản phẩm "Ngoại truyện Wonderlandia": dữ liệu và tranh minh hoạ SVG (viewBox 0 0 320 400).
# Các hình #bz-zumi, #bz-karou, #bz-spark nằm trong zumi-defs.svg.

KAROU_SYMBOL = (
    '<g id="bz-karou">'
    '<ellipse cx="-12" cy="0" rx="11" ry="6" fill="#fff" stroke="#E5DED6"/>'
    '<ellipse cx="12" cy="0" rx="11" ry="6" fill="#fff" stroke="#E5DED6"/>'
    '<rect x="-16" y="-16" width="9" height="13" rx="3" fill="#FFE1CF"/><rect x="7" y="-16" width="9" height="13" rx="3" fill="#FFE1CF"/>'
    '<rect x="-21" y="-32" width="42" height="19" rx="7" fill="#9CC3E6"/>'
    '<ellipse cx="-27" cy="-46" rx="7" ry="14" fill="#E0B04F" transform="rotate(18 -27 -46)"/>'
    '<ellipse cx="27" cy="-46" rx="7" ry="14" fill="#E0B04F" transform="rotate(-18 27 -46)"/>'
    '<circle cx="-31" cy="-33" r="5" fill="#FFE1CF"/><circle cx="31" cy="-33" r="5" fill="#FFE1CF"/>'
    '<path d="M-22 -62Q0 -70 22 -62L26 -27Q0 -21 -26 -27Z" fill="#E0B04F"/>'
    '<path d="M-11 -64L0 -53L11 -64Z" fill="#CFA040"/>'
    '<circle cx="0" cy="-45" r="2.2" fill="#B98A34"/><circle cx="0" cy="-36" r="2.2" fill="#B98A34"/>'
    '<circle cx="-29" cy="-90" r="6" fill="#FFD9C7"/><circle cx="29" cy="-90" r="6" fill="#FFD9C7"/>'
    '<circle cx="0" cy="-92" r="30" fill="#FFE3D3"/>'
    '<path d="M-32 -90Q-35 -127 0 -127Q35 -127 32 -90Q27 -104 18 -100Q12 -111 4 -102Q-4 -113 -12 -101Q-20 -109 -27 -97Z" fill="#F2A24A"/>'
    '<path d="M0 -126q-3-11-12-12q4 9 12 12zM0 -126q3-13 12-13q-3 10-12 13z" fill="#F2A24A"/>'
    '<ellipse cx="-11" cy="-87" rx="7" ry="8.5" fill="#6B3E1E"/><ellipse cx="11" cy="-87" rx="7" ry="8.5" fill="#6B3E1E"/>'
    '<circle cx="-13" cy="-90" r="2.8" fill="#fff"/><circle cx="9" cy="-90" r="2.8" fill="#fff"/>'
    '<circle cx="-9" cy="-84" r="1.2" fill="#fff"/><circle cx="13" cy="-84" r="1.2" fill="#fff"/>'
    '<ellipse cx="-20" cy="-78" rx="5" ry="3" fill="#F4A08F" opacity=".6"/><ellipse cx="20" cy="-78" rx="5" ry="3" fill="#F4A08F" opacity=".6"/>'
    '<path d="M-4 -75q4 4 8 0" stroke="#8A4A2A" stroke-width="2" fill="none" stroke-linecap="round"/>'
    '</g>'
)

def stars(pts, cls='tw'):
    return ''.join(f'<circle class="{cls}" cx="{x}" cy="{y}" r="{r}" fill="#fff" style="animation-delay:{d}s"/>' for x, y, r, d in pts)

STAR_PTS = [(24,40,1.6,0),(70,22,1.2,.6),(118,58,1.8,1.2),(160,30,1.2,.3),(210,48,1.5,1.6),(290,30,1.3,.9),(300,120,1.6,.2),(40,120,1.2,1.4),(140,110,1,2),(250,140,1.3,.7),(20,200,1.4,1.1),(300,210,1.1,1.8)]

SCENES = {
'flight': f'''<defs><linearGradient id="tg1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1E1A45"/><stop offset=".6" stop-color="#4E3A86"/><stop offset="1" stop-color="#F2A7B5"/></linearGradient></defs>
<rect width="320" height="400" fill="url(#tg1)"/>{stars(STAR_PTS)}
<circle cx="262" cy="70" r="22" fill="#FFF3C4"/><circle cx="273" cy="62" r="20" fill="#272055"/>
<path d="M104 344Q150 262 196 214" stroke="#FFD98A" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round" fill="none" class="dash"/>
<g fill="#fff" opacity=".9"><ellipse cx="250" cy="372" rx="60" ry="20"/><ellipse cx="292" cy="358" rx="40" ry="18"/><ellipse cx="210" cy="380" rx="40" ry="14"/></g>
<polygon points="26,334 92,282 158,334" fill="#3A2F6B"/><rect x="42" y="332" width="100" height="70" fill="#4A3F80"/>
<rect x="80" y="346" width="26" height="26" rx="3" fill="#FFD98A" class="glow"/><path d="M93 346v26M80 359h26" stroke="#4A3F80" stroke-width="2"/>
<g class="fly"><image href="assets/c/zumi.webp" x="128" y="118" width="168" height="146" preserveAspectRatio="xMidYMax meet"/><image href="assets/c/k-front.webp" x="140" y="128" width="40" height="84" preserveAspectRatio="xMidYMax meet"/></g>
<use href="#bz-spark" fill="#FFC94D" transform="translate(70 90) scale(.8)" class="tw"/>''',

'door': f'''<rect width="320" height="400" fill="#2B2340"/>
<rect x="0" y="0" width="58" height="400" fill="#B9A3E3"/><rect x="8" y="30" width="42" height="6" fill="#fff" opacity=".5"/><rect x="8" y="360" width="42" height="6" fill="#fff" opacity=".5"/>
<rect x="262" y="0" width="58" height="400" fill="#F07A6A"/><rect x="270" y="30" width="42" height="6" fill="#fff" opacity=".5"/><rect x="270" y="360" width="42" height="6" fill="#fff" opacity=".5"/>
<polygon points="58,400 262,400 196,250 124,250" fill="#5A4A7A"/>
<rect x="58" y="60" width="70" height="230" fill="#43376A"/><rect x="192" y="60" width="70" height="230" fill="#3D3263"/>
<rect x="76" y="110" width="22" height="28" rx="11" fill="#FFD98A" class="glow"/><rect x="214" y="150" width="22" height="28" rx="11" fill="#FFD98A" class="glow" style="animation-delay:1s"/>
<path d="M58 80Q160 130 262 80" stroke="#FFF3C4" stroke-width="1.5" fill="none"/>
{''.join(f'<circle class="tw" cx="{58+i*20.4}" cy="{80+50*(1-((i-5)/5)**2)*0.98:.1f}" r="4" fill="{c}" style="animation-delay:{i*.2:.1f}s"/>' for i, c in enumerate(['#FFC94D','#9FD8DC','#F07A6A','#B9A3E3']*3) if i < 11)}
<circle cx="160" cy="215" r="58" fill="#FFE9A8" opacity=".25" class="glow"/>
<path d="M126 252V210a34 34 0 0 1 68 0V252Z" fill="#FFE9A8"/><path d="M134 252V212a26 26 0 0 1 52 0V252Z" fill="#FFF6D8"/>
<image class="peek" href="assets/c/zumi.webp" x="134" y="192" width="52" height="46" preserveAspectRatio="xMidYMax meet"/>
<image href="assets/c/k-back.webp" x="126" y="282" width="68" height="124" preserveAspectRatio="xMidYMax meet"/>''',

'globe': f'''<rect width="320" height="400" fill="#EDE4FB"/>
<circle cx="160" cy="200" r="112" fill="#fff" opacity=".55"/>
<ellipse cx="160" cy="286" rx="86" ry="18" fill="#DCD0F3"/>
<image href="assets/c/k-front.webp" x="125" y="176" width="70" height="118" preserveAspectRatio="xMidYMax meet"/>
<circle cx="160" cy="132" r="22" fill="#FFF3C4" opacity=".7" class="glow"/><ellipse cx="160" cy="132" rx="9" ry="11" fill="#FFC94D"/>
{''.join(f'<circle class="rise" cx="{x}" cy="{y}" r="{r}" fill="{c}" style="animation-delay:{d}s"/>' for x, y, r, c, d in [(100,260,4,'#F07A6A',0),(130,230,3,'#9FD8DC',.5),(196,250,4,'#B9A3E3',1),(220,220,3,'#FFC94D',1.5),(118,190,3,'#B9A3E3',.8),(206,180,3.5,'#F07A6A',2),(150,170,2.5,'#9FD8DC',1.2),(180,210,3,'#FFC94D',.3),(90,220,2.5,'#9FD8DC',2.4),(234,260,3,'#F07A6A',1.8)])}
<circle cx="160" cy="200" r="112" fill="none" stroke="#fff" stroke-width="5"/><path d="M98 120a90 90 0 0 1 60-34" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>
<path d="M84 300h152l-18 62H102Z" fill="#9C84D8"/><rect x="118" y="322" width="84" height="20" rx="6" fill="#FFC94D"/>
<text x="160" y="336" text-anchor="middle" font-size="11" font-weight="800" fill="#2B2340" font-family="Be Vietnam Pro, sans-serif">CÂU HỎI BAY ĐI</text>''',

'rain': f'''<defs><linearGradient id="tg4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3B3A6B"/><stop offset="1" stop-color="#8E8FC8"/></linearGradient></defs>
<rect width="320" height="400" fill="url(#tg4)"/>
{''.join(f'<path class="fall" d="M{x} {y}q5 8 0 12q-5-4 0-12z" fill="{c}" style="animation-delay:{d}s"/>' for x, y, c, d in [(40,40,'#9FD8DC',0),(90,90,'#F07A6A',.6),(250,60,'#FFC94D',1.2),(290,140,'#B9A3E3',.3),(30,170,'#FFC94D',1.6),(220,30,'#9FD8DC',.9),(150,50,'#B9A3E3',1.9),(270,230,'#F07A6A',.4),(60,250,'#B9A3E3',1.1),(300,300,'#9FD8DC',1.4)])}
<rect x="40" y="350" width="240" height="50" fill="#6C6A9E"/><rect x="70" y="326" width="180" height="26" fill="#7C7AAE"/>
<image href="assets/c/k14.webp" x="48" y="176" width="170" height="180" preserveAspectRatio="xMidYMax meet"/>
<g class="fly"><image href="assets/c/zumi.webp" x="210" y="170" width="88" height="77" preserveAspectRatio="xMidYMax meet"/></g>
<ellipse cx="200" cy="378" rx="50" ry="8" fill="#9FD8DC" opacity=".5"/>''',

'stars': f'''<rect width="320" height="400" fill="#15122F"/>{stars(STAR_PTS)}{stars([(60,70,2,.4),(250,90,2,1),(180,160,1.6,1.7),(90,180,1.8,.2)])}
<polygon points="130,340 190,340 300,40 20,40" fill="#FFF3C4" opacity=".07"/>
<g class="fly"><g fill="#fff"><ellipse cx="160" cy="292" rx="90" ry="26"/><ellipse cx="110" cy="276" rx="40" ry="24"/><ellipse cx="200" cy="270" rx="46" ry="28"/><ellipse cx="156" cy="262" rx="36" ry="24"/></g>
<image href="assets/c/k-side.webp" x="100" y="186" width="52" height="104" preserveAspectRatio="xMidYMax meet"/><image href="assets/c/zumi.webp" x="178" y="206" width="74" height="64" preserveAspectRatio="xMidYMax meet"/></g>
<ellipse cx="160" cy="362" rx="56" ry="12" fill="#E9D3B8"/><path d="M112 362q0-30 48-32q48 2 48 32Z" fill="#F4E6D4"/><circle cx="160" cy="350" r="5" fill="#9FD8DC" class="glow"/>
<use href="#bz-spark" fill="#FFC94D" transform="translate(60 120) scale(.9)" class="tw"/><use href="#bz-spark" fill="#B9A3E3" transform="translate(270 180) scale(.7)" class="tw"/>''',

'advent': f'''<rect width="320" height="400" fill="#FFF1DC"/>
<polygon points="40,150 160,62 280,150" fill="#9C84D8"/><rect x="52" y="148" width="216" height="224" rx="10" fill="#B9A3E3"/>
<text x="160" y="128" text-anchor="middle" font-size="20" font-weight="800" fill="#FFC94D" font-family="Baloo 2, sans-serif">24</text>
{''.join(f'<g><rect x="{66+(i%4)*48}" y="{162+(i//4)*34}" width="40" height="28" rx="5" fill="{"#fff" if i in (3,8,13,18) else "#CDBDF0"}"/><text x="{86+(i%4)*48}" y="{181+(i//4)*34}" text-anchor="middle" font-size="12" font-weight="700" fill="{"#F07A6A" if i in (3,8,13,18) else "#6A4BC4"}" font-family="Be Vietnam Pro, sans-serif">{i+1}</text></g>' for i in range(24))}
<g class="fly"><image href="assets/c/zumi.webp" x="236" y="74" width="54" height="47" preserveAspectRatio="xMidYMax meet"/></g>
<image href="assets/c/k01.webp" x="2" y="296" width="86" height="104" preserveAspectRatio="xMidYMax meet"/>
<rect x="150" y="148" width="20" height="224" fill="#F07A6A" opacity=".85"/>
<use href="#bz-spark" fill="#FFC94D" transform="translate(286 300) scale(.9)" class="tw"/>''',
}

TALES = [
 {'id':'flight','price':690000,'bg':'#2A2257',
  'vi':{'name':'Chuyến bay đầu tiên','type':'Diorama lơ lửng có đèn','line':'Karou ngồi trên vòng quỹ đạo của ZUMI, bay khỏi mái nhà mình.',
        'story':'Đêm hôm ấy, câu hỏi của Karou sáng lên như một vì sao. ZUMI bay đến bên cửa sổ, chìa một vòng quỹ đạo và mời cậu ngồi lên. Hai bạn bay qua mái nhà, qua những đám mây, tới nơi mọi câu hỏi được lắng nghe.',
        'spec':'Cao khoảng 20 cm · nhân vật gắn thanh acrylic trong nên trông như lơ lửng · đế có đèn sao, sạc USB-C'},
  'en':{'name':'The First Flight','type':'Floating diorama with light','line':'Karou rides ZUMI’s orbit ring, flying up from his rooftop.',
        'story':'That night, Karou’s question glowed like a star. ZUMI floated to his window, held out an orbit ring and invited him aboard. Together they flew over the rooftops and the clouds, to the place where every question is heard.',
        'spec':'About 20 cm tall · figures on a clear acrylic rod so they seem to float · star-light base, USB-C'}},
 {'id':'door','price':890000,'bg':'#2B2340',
  'vi':{'name':'Cánh cửa Wonderlandia','type':'Book nook kẹp giá sách','line':'Một con hẻm nhỏ giữa hai cuốn sách, dẫn tới cánh cửa phát sáng.',
        'story':'Ở giữa giá sách nhà Karou có một khe hẹp mà người lớn chẳng bao giờ để ý. Mỗi tối, đèn trong con hẻm lại sáng lên, và từ sau cánh cửa tròn, ZUMI ló đầu ra hỏi: “Hôm nay cậu muốn khám phá điều gì?”.',
        'spec':'Rộng khoảng 10 cm, đặt vừa giữa hai cuốn sách · đèn LED dây ấm · Karou và ZUMI tháo rời được'},
  'en':{'name':'The Door to Wonderlandia','type':'Bookshelf book nook','line':'A tiny alley between two books, leading to a glowing door.',
        'story':'Between the books on Karou’s shelf is a narrow gap grown-ups never notice. Each evening the little alley lights up, and from behind the round door ZUMI peeks out to ask: “What would you like to explore today?”.',
        'spec':'About 10 cm wide, fits between two books · warm LED string lights · removable Karou and ZUMI'}},
 {'id':'globe','price':390000,'bg':'#EDE4FB',
  'vi':{'name':'Câu hỏi bay đi','type':'Quả cầu tuyết','line':'Lắc lên là kim tuyến bảy màu bay như những câu hỏi.',
        'story':'Mỗi lần Karou thắc mắc điều gì, một hạt sáng nhỏ lại rời khỏi tay cậu và bay lên trời. Lắc quả cầu, những hạt kim tuyến bảy màu xoay tròn, như hàng trăm câu hỏi đang trên đường tới Wonderlandia.',
        'spec':'Đường kính khoảng 10 cm · kim tuyến pastel · đế in tên ngoại truyện bằng mực ánh vàng'},
  'en':{'name':'Questions Take Flight','type':'Snow globe','line':'Shake it and rainbow glitter flies up like questions.',
        'story':'Whenever Karou wonders about something, a tiny light leaves his hand and floats into the sky. Shake the globe and pastel glitter swirls around, like hundreds of questions on their way to Wonderlandia.',
        'spec':'About 10 cm across · pastel glitter · base printed with the tale’s title in gold'}},
 {'id':'rain','price':590000,'bg':'#3B3A6B',
  'vi':{'name':'Lắng nghe cơn mưa','type':'Diorama giọt màu resin','line':'Karou cầm ô đứng nghe mưa, ZUMI biến từng giọt thành màu.',
        'story':'Trời mưa, Karou không chạy vào nhà mà đứng lại trên bậc thềm. Cậu nhắm mắt lắng nghe: tí tách, lộp độp, rào rào. Bên cạnh, ZUMI biến mỗi tiếng mưa thành một giọt màu lơ lửng giữa không trung.',
        'spec':'Cao khoảng 15 cm · giọt mưa resin trong gắn dây mảnh · vũng nước phản chiếu màu trên đế'},
  'en':{'name':'Listening to the Rain','type':'Resin raindrop diorama','line':'Karou listens to the rain while ZUMI turns each drop into color.',
        'story':'When it rains, Karou doesn’t run inside. He stands on the steps, eyes closed, listening: pitter, patter, whoosh. Beside him, ZUMI turns every sound of the rain into a drop of color floating in the air.',
        'spec':'About 15 cm tall · clear resin raindrops on fine wires · a reflective puddle on the base'}},
 {'id':'stars','price':650000,'bg':'#15122F',
  'vi':{'name':'Đêm ngắm sao','type':'Đèn chiếu sao','line':'Karou và ZUMI trên đám mây, phần đế chiếu sao lên trần.',
        'story':'Trước khi ngủ, Karou và ZUMI nằm trên một đám mây bông, đếm sao và đặt tên cho từng chòm. Bật đèn lên, cả căn phòng của bé cũng phủ đầy những vì sao ấy.',
        'spec':'Cao khoảng 18 cm · đế chiếu sao và hình ZUMI lên trần · hẹn giờ tắt 30 phút'},
  'en':{'name':'Stargazing Night','type':'Star projector','line':'Karou and ZUMI on a cloud, with a base that projects stars.',
        'story':'Before bed, Karou and ZUMI lie on a fluffy cloud, counting stars and naming every constellation. Switch it on, and your child’s room fills with those same stars.',
        'spec':'About 18 cm tall · projects stars and ZUMI shapes onto the ceiling · 30-minute sleep timer'}},
 {'id':'advent','price':1290000,'bg':'#FFF1DC',
  'vi':{'name':'24 ngày ở Wonderlandia','type':'Lịch đếm ngược','line':'24 ô bất ngờ, mở hết là ghép thành một cảnh hoàn chỉnh.',
        'story':'Karou nhận được một ngôi nhà nhỏ có 24 cánh cửa. Mỗi sáng, cậu mở một cửa và gặp một điều bất ngờ: một figure tí hon, một sticker hay một câu hỏi lạ. Đến ngày thứ 24, tất cả ghép lại thành cả một Wonderlandia.',
        'spec':'24 ô: mini figure, sticker, thẻ câu hỏi song ngữ · hợp đếm ngược Giáng sinh hoặc Tết'},
  'en':{'name':'24 Days in Wonderlandia','type':'Countdown calendar','line':'24 surprise doors that build one complete scene.',
        'story':'Karou receives a little house with 24 doors. Each morning he opens one and finds a surprise: a tiny figure, a sticker or a curious question. By day 24, everything fits together into a whole Wonderlandia.',
        'spec':'24 doors: mini figures, stickers, bilingual question cards · for a Christmas or Tet countdown'}},
]
