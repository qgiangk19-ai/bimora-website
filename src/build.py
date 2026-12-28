import re, json, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tales import TALES, SCENES, KAROU_SYMBOL

import pathlib
HERE = pathlib.Path(__file__).resolve().parent
OUT = str(HERE.parent / 'dist')
SITE = 'https://bimora.netlify.app'   # đổi khi có tên miền thật

SHOP = {
    'zalo': '', 'phone': '', 'email': '',
    'facebook': '', 'youtube': '', 'shopee': '',
    'domain': '', 'freeShip': 500000, 'shipFee': 30000,
    'shipDays': '2–5', 'returnDays': '7',
    'samplePrices': True,
    'bank': {'name': '', 'account': '', 'holder': ''},
    'coupons': {'ZUMI10': {'pct': 10, 'min': 300000}},
}

def prod(id, char, price, tags, pairs, imgs, vi, en, badge=None, was=None):
    keys = ['name', 'line', 'idea', 'kid', 'mom', 'mat', 'age']
    d = {'id': id, 'char': char, 'price': price, 'tags': tags, 'pairs': pairs, 'imgs': imgs,
         'vi': dict(zip(keys, vi)), 'en': dict(zip(keys, en))}
    if badge: d['badge'] = badge
    if was: d['was'] = was
    return d

P = [
 prod('lamp','zumi',590000,['3-5','6+','gift'],['cards','journal','gift'],['lamp-1','lamp-2'],
  ['Đèn ngủ ZUMI “Nghe là đổi màu”','Vỗ tay, hát ru: mỗi âm thanh đổi một màu.','Đèn ngủ hình ZUMI với ba vòng quỹ đạo trong mờ. Micro nhỏ trên đế nghe tiếng vỗ tay, lời hát ru hay tiếng chuông và đổi sang một màu riêng cho mỗi âm thanh, đúng như năng lực của ZUMI trong phim.','vỗ tay một cái là thấy phép màu.','ánh sáng dịu, nút chế độ trên đế, sạc USB-C.','Nhựa ABS · silicone · đế nhám','3 tuổi+'],
  ['ZUMI Sound-to-Color Night Light','Clap or sing: every sound glows a new color.','A ZUMI night light with three frosted orbit rings. A small mic in the base hears a clap, a lullaby or a bell and glows a different color for each sound, just like ZUMI’s power in the show.','one clap and the magic happens.','soft light, a mode button on the base, USB-C charging.','ABS plastic · silicone · matte base','3+ years'], badge=['Bán chạy','Bestseller']),
 prod('music','zumi',450000,['3-5','6+','gift'],['lamp','plush'],['music-1','music-2'],
  ['Hộp nhạc Quỹ Đạo','Lên dây cót, ZUMI xoay theo nhạc phim.','Hộp nhạc màu hồng đào, trên nắp là ZUMI với ba vòng quỹ đạo xoay theo giai điệu chủ đề của phim. Ba nút màu phía trước gợi lại các màu âm thanh của ZUMI.','tự lên dây và xem ZUMI “nhảy múa”.','chạy bằng dây cót hoặc cổng USB-C, nhạc ru nhẹ trước giờ ngủ.','Gỗ sơn · chìa dây cót bằng đồng','3 tuổi+'],
  ['Orbit Music Box','Wind it up and ZUMI spins to the theme song.','A peach music box topped with ZUMI and three orbit rings that turn to the show’s theme tune. Three colored dots on the front echo ZUMI’s sound colors.','winds it up and watches ZUMI dance.','wind-up key or USB-C, a gentle bedtime melody.','Painted wood · brass wind-up key','3+ years']),
 prod('journal','zumi',159000,['3-5','6+'],['cards','lamp'],['journal-1','journal-2'],
  ['Sổ câu hỏi “What if…?”','Viết câu hỏi, vẽ Wonderbit của riêng con.','Sổ bìa cứng màu tím với ZUMI trên bìa, dây chun giữ sổ và ruy băng đánh dấu trang. Trang đầu để bé ghi tên, mỗi trang có ô viết “câu hỏi tò mò nhất hôm nay” và chỗ vẽ Wonderbit của riêng con.','được tự vẽ nhân vật của riêng mình.','lưu lại trí tưởng tượng của con qua từng năm.','Bìa cứng · giấy không chói','4 tuổi+'],
  ['“What if…?” Question Journal','Write questions, draw your own Wonderbit.','A purple hardcover journal with ZUMI on the cover, an elastic band and a ribbon bookmark. The first page is for your child’s name; every page has a box for “today’s most curious question” and space to draw their own Wonderbit.','draws a character all of their own.','keeps your child’s imagination, year after year.','Hardcover · anti-glare paper','4+ years']),
 prod('stacker','zumi',290000,['0-2'],['plush','cards'],['stacker-1','stacker-2'],
  ['Tháp xếp vòng ZUMI','Bốn vòng màu và quả cầu mắt ZUMI trên đỉnh.','Bốn vòng xếp màu san hô, vàng, xanh ngọc và tím oải hương lồng vào trụ, trên đỉnh là quả cầu mắt ZUMI. Vòng lớn nhất có gai nhỏ để bé cầm và cảm nhận.','xếp, tháo, lắc và nhận ra từng màu.','luyện vận động tinh và nhận biết màu sắc, kích thước.','Silicone mềm','12 tháng+'],
  ['Orbit Ring Stacker','Four colored rings and a ZUMI eye ball on top.','Four rings in coral, yellow, aqua and lavender stack on a post, topped with a ZUMI eye ball. The largest ring has soft bumps to grip and feel.','stacks, unstacks and learns each color.','builds fine motor skills and color and size recognition.','Soft silicone','12 months+']),
 prod('plush','zumi',350000,['0-2','gift'],['stacker','music'],['plush-1'],
  ['Thú bông cảm giác ZUMI','Mỗi vòng một chất liệu để bé sờ và nghe.','ZUMI bằng bông với ba vòng quỹ đạo mềm, mỗi vòng một chất liệu: lông xù, vải nổi hạt và vải bông, hai quả cầu vàng ở đầu vòng để bé nắm. Con mắt được thêu, không có chi tiết cứng.','ôm, bóp và khám phá từng chất liệu.','kích thích giác quan, mắt thêu chắc chắn.','Vải lông · vải minky · bông','6 tháng+'],
  ['ZUMI Sensory Plush','Each ring a different texture to touch.','A plush ZUMI with three soft orbit rings, each in a different texture: fluffy bouclé, bumpy minky and soft cotton, with two yellow balls to grab. The eye is embroidered, with no hard parts.','hugs, squeezes and explores every texture.','sensory play, a securely embroidered eye.','Bouclé · minky · cotton fill','6 months+']),
 prod('cards','zumi',199000,['0-2','3-5'],['lamp','journal'],['cards-1'],
  ['Thẻ song ngữ “Âm thanh có màu”','Bộ 50 thẻ từ tượng thanh Việt – Anh.','Bộ 50 thẻ từ tượng thanh Việt – Anh như Leng keng – Ding!, Tích tắc – Tick-tock!, Vù vù – Whoosh. Mỗi âm thanh có một màu và hình riêng, kèm mã QR để nghe âm thanh thật.','đoán âm thanh và bắt chước tiếng.','học tiếng Anh tự nhiên qua trò chơi.','Giấy cứng bo góc · hộp giấy','2 tuổi+'],
  ['“Sounds Have Colors” Cards','50 Vietnamese–English sound-word cards.','A set of 50 sound-word cards in Vietnamese and English, such as Leng keng – Ding!, Tích tắc – Tick-tock!, Vù vù – Whoosh. Each sound has its own color and picture, plus a QR code to hear the real sound.','guesses the sound and copies it.','natural English learning through play.','Thick card, rounded corners · paper box','2+ years']),
 prod('kbox','karou',250000,['3-5','6+','gift'],['kcombo','kplush'],['bbox-1','bsheet-1'],
  ['Blind Box Karou – Series 1','1 hộp mù, 16 mẫu để sưu tầm, có mẫu bí mật.','Hộp mù “Thế giới của Karou”: mỗi hộp có một figure Karou ngẫu nhiên trong 16 khoảnh khắc thường ngày như đọc sách, đá bóng, ngày mưa, máy bay giấy… Mẫu bí mật là khoảnh khắc Karou gặp ZUMI.','hồi hộp mở hộp và sưu tầm đủ 16 mẫu.','figure nhỏ xinh, đế tròn chắc chắn, hộp in song ngữ.','Nhựa PVC · hộp giấy','3 tuổi+'],
  ['Karou Blind Box – Series 1','1 mystery box, 16 to collect, with a secret.','“Little World of Karou” blind box: each box holds one random Karou figure from 16 everyday moments such as reading, playing ball, a rainy day and a paper airplane. The secret figure is the moment Karou meets ZUMI.','the thrill of opening and collecting all 16.','small, sturdy figures on round bases, bilingual box.','PVC · paper box','3+ years'], badge=['Mới','New']),
 prod('kcombo','karou',1450000,['6+','gift'],['kplush','bag'],['bcombo-1','bsheet-1'],
  ['Combo 6 hộp mù Karou','6 hộp mù kèm khay trưng bày, có thể trúng mẫu bí mật.','Trọn khay 6 hộp mù Karou Series 1 kèm tấm bìa trưng bày “Little World of Karou”. Mỗi hộp một figure ngẫu nhiên, có cơ hội trúng mẫu bí mật Karou gặp ZUMI.','mở liền 6 hộp và xếp thành một góc trưng bày.','quà sinh nhật trọn bộ, khay giấy đứng vững trên kệ.','6 figure PVC · khay giấy','3 tuổi+'],
  ['Karou 6-Box Combo','6 blind boxes with a display tray, may include the secret.','A full tray of six Karou Series 1 blind boxes with a “Little World of Karou” display header. Each box holds one random figure, with a chance of the secret Karou-meets-ZUMI figure.','opens six boxes and builds a little display corner.','a complete birthday gift; the tray stands neatly on a shelf.','6 PVC figures · paper tray','3+ years'], badge=['Combo','Bundle'], was=1500000),
 prod('kplush','karou',390000,['3-5','gift'],['kbox','lamp'],['kplush-1'],
  ['Thú bông Karou có túi áo','Karou bông với ZUMI nhỏ trong túi áo khoác.','Karou bằng bông mềm với túm tóc mầm, đôi mắt thêu lấp lánh, áo khoác vàng mù tạt và quần xanh. Trong túi áo là một ZUMI bông nhỏ để bé lấy ra, cho vào.','ôm Karou và chơi trò cất ZUMI vào túi.','mắt thêu, vải mềm, đường may chắc.','Vải minky · bông','3 tuổi+'],
  ['Karou Plush with Pocket','Plush Karou with a little ZUMI in his coat pocket.','A soft Karou plush with his little sprout of hair, sparkling embroidered eyes, mustard coat and blue shorts. In his coat pocket sits a tiny plush ZUMI to take out and tuck back in.','cuddles Karou and plays hide-ZUMI-in-the-pocket.','embroidered eyes, soft fabric, sturdy stitching.','Minky fabric · cotton fill','3+ years'], badge=['Mới','New']),
 prod('kexplore','karou',420000,['3-5','6+','gift'],['cards','lamp'],['kexplore-1','kexplore-2'],
  ['Bộ thám hiểm âm thanh của Karou','Đồ nghề đi săn âm thanh như Karou trong tập 1.','Hộp quà gồm ống nghe phễu, chuông đồng, còi chim gỗ và ống mưa hạt màu, kèm bảng kẹp “Hôm nay con nghe thấy…” để bé đánh dấu gió, chim, chuông, mưa, lá xào xạc, cùng bút chì và một ZUMI mini.','đi khắp nhà “săn” âm thanh và đánh dấu vào bảng.','chơi không cần màn hình, luyện kỹ năng lắng nghe và quan sát.','Gỗ · nhựa · hộp giấy','3 tuổi+'],
  ['Karou’s Sound Explorer Kit','Sound-hunting gear, just like Karou in episode 1.','A gift box with a funnel listening tube, a brass bell, a wooden bird whistle and a colorful rain stick, plus a “Today I heard…” clipboard to tick off wind, birds, bells, rain and rustling leaves, a pencil and a mini ZUMI.','hunts for sounds around the house and ticks them off.','screen-free play that builds listening and observation.','Wood · plastic · paper box','3+ years'], badge=['Mới','New']),
 prod('bag','karou',490000,['3-5'],['kplush','kbox'],['bag-1','bag-2','bag-3'],
  ['Balo áo khoác Karou','Balo mẫu giáo may như áo khoác của Karou.','Balo mẫu giáo màu vàng mù tạt may theo chiếc áo khoác của Karou: cổ áo, hai cúc và túi trước. Mặt sau có đệm lưới thoáng, dây cài ngực và thẻ tên; bên trong có lớp lót họa tiết ZUMI và nhiều ngăn nhỏ. Kèm móc khoá ZUMI.','đeo lên là thành Karou trong phim.','đệm lưng thoáng, dây cài ngực, có thẻ ghi tên và số điện thoại.','Vải canvas · lót vải họa tiết','3 tuổi+'],
  ['Karou Coat Backpack','A preschool backpack made like Karou’s coat.','A mustard preschool backpack made like Karou’s coat: collar, two buttons and a front pocket. The back has breathable mesh padding, a chest strap and a name tag; inside is a ZUMI-print lining with small pockets. Comes with a ZUMI keychain.','puts it on and becomes Karou from the show.','breathable back, chest strap, a tag for name and phone number.','Canvas · printed lining','3+ years'], badge=['Karou','Karou']),
 prod('gift','zumi',890000,['3-5','6+','gift'],['bag','music'],['gift-1'],
  ['Hộp quà Wonderlandia','Đèn ngủ, sổ và bộ thẻ trong một hộp quà.','Hộp quà tím buộc nơ hồng đào, gồm đèn ngủ ZUMI, sổ câu hỏi “What if…?” và bộ 50 thẻ song ngữ, kèm thiệp “Quà tặng đặc biệt” để ghi lời chúc cho bé.','mở quà như bước vào thế giới trong phim.','quà sẵn sàng cho sinh nhật, 1/6, Trung thu, Tết.','Combo 3 món','Quà tặng'],
  ['Wonderlandia Gift Box','Night light, journal and cards in one gift box.','A lavender gift box tied with a peach ribbon, holding the ZUMI night light, the “What if…?” journal and the 50 bilingual sound cards, plus a “Special gift” card for your message.','opening it feels like stepping into the show.','ready for birthdays, Children’s Day, Mid-Autumn and Tet.','3-item bundle','Gift'], badge=['Combo','Bundle'], was=948000),
]

AGES = [
 {'id':'all','bg':'var(--card)','vi':['Tất cả','Cả bộ sưu tập'],'en':['All','The whole collection']},
 {'id':'0-2','bg':'var(--aqua)','vi':['0–2 tuổi','Chạm, nghe, cảm nhận'],'en':['0–2 years','Touch, listen, feel']},
 {'id':'3-5','bg':'var(--cream)','vi':['3–5 tuổi','Hỏi và khám phá'],'en':['3–5 years','Ask and explore']},
 {'id':'6+','bg':'var(--lilac)','vi':['6 tuổi+','Sáng tạo, kể chuyện'],'en':['6+ years','Create and tell stories']},
 {'id':'gift','bg':'var(--peach)','vi':['Quà tặng','Sinh nhật, lễ, Tết'],'en':['Gifts','Birthdays and holidays']},
]

TIPS = [
 {'bg':'var(--lilac)','st':'var(--pri)','ic':'<path d="M9 9a3 3 0 1 1 4 2.8c-.6.3-1 .9-1 1.6V15"/><circle cx="12" cy="19" r=".6"/>',
  'vi':['Khơi gợi câu hỏi “Nếu… thì sao?”','Thay vì trả lời ngay, hãy hỏi lại con “Con nghĩ sao?”. Bắt đầu bằng những thứ quanh nhà: nếu cái ghế biết đi thì sao? Nếu mưa có vị kẹo thì sao? Ghi câu hỏi hay nhất của tuần vào sổ.'],
  'en':['Spark “What if…?” questions','Instead of answering right away, ask back: “What do you think?”. Start with things around the house: what if the chair could walk? What if rain tasted like candy? Write the best question of the week in a notebook.']},
 {'bg':'var(--peach)','st':'#D0583F','ic':'<path d="M9 18V6l10-2v12"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="16.5" cy="16" r="2.5"/>',
  'vi':['Trò chơi “Tô màu âm thanh”','Mẹ tạo một âm thanh (gõ thìa, vò giấy, rót nước), con nhắm mắt nghe rồi chọn một bút màu cho âm thanh đó và vẽ. Hỏi con vì sao chọn màu ấy, giống như ZUMI.'],
  'en':['The “Color a sound” game','Make a sound (tap a spoon, crumple paper, pour water). Your child listens with eyes closed, then picks a crayon for that sound and draws it. Ask why they chose that color, just like ZUMI.']},
 {'bg':'var(--aqua)','st':'var(--teal)','ic':'<path d="M4 5h9v9H8l-4 3z"/><path d="M13 9h7v9l-3-2h-4"/>',
  'vi':['Học tiếng Anh qua từ tượng thanh','Leng keng là Ding!, vù vù là Whoosh, tõm là Splash, gâu gâu là Woof. Mỗi ngày một từ: mẹ nói tiếng Việt, con đáp bằng tiếng Anh, rồi đổi vai.'],
  'en':['Learn English with sound words','Leng keng is Ding!, vù vù is Whoosh, tõm is Splash, gâu gâu is Woof. One word a day: you say it in Vietnamese, your child answers in English, then swap.']},
]

FAQ = [
 {'vi':['Bao lâu thì nhận được hàng?','Đơn hàng được giao trong {shipDays} ngày làm việc tuỳ khu vực. Đơn từ {free} được miễn phí giao hàng.'],
  'en':['How long does delivery take?','Orders arrive within {shipDays} working days depending on your area. Delivery is free on orders from {free}.']},
 {'vi':['Đổi trả như thế nào?','Mẹ có thể đổi trong {returnDays} ngày nếu sản phẩm lỗi do sản xuất hoặc giao nhầm. Giữ nguyên hộp và nhắn shop qua Zalo kèm mã đơn hàng.'],
  'en':['What is the return policy?','You can exchange within {returnDays} days if an item has a manufacturing fault or was sent by mistake. Keep the box and message us on Zalo with your order code.']},
 {'vi':['Sản phẩm có phù hợp với bé nhà mình không?','Mỗi sản phẩm đều ghi rõ độ tuổi phù hợp và chất liệu trong trang chi tiết. Mẹ chọn theo độ tuổi của con và luôn trông bé khi chơi với đồ chơi nhỏ.'],
  'en':['Is it right for my child?','Every product lists its recommended age and materials on its detail page. Choose by your child’s age and always supervise young children with small toys.']},
 {'vi':['Thanh toán bằng cách nào?','Mẹ có thể thanh toán khi nhận hàng (COD) hoặc chuyển khoản. Khi chọn chuyển khoản, hãy ghi mã đơn hàng trong nội dung.'],
  'en':['How can I pay?','Pay cash on delivery or by bank transfer. For bank transfers, put your order code in the payment reference.']},
 {'vi':['Shop có gói quà và viết thiệp không?','Có. Mẹ ghi lời chúc trong ô ghi chú khi đặt hàng. Hộp quà Wonderlandia đã có sẵn thiệp để bé ghi “câu hỏi đầu tiên”.'],
  'en':['Do you gift-wrap and write cards?','Yes. Add your message in the note when ordering. The Wonderlandia Gift Box already includes a card for your child’s “very first question”.']},
 {'vi':['Xem phim WONDERBITS ở đâu?','Tập 1 “ZUMI và những âm thanh có màu” sắp ra mắt trên kênh YouTube của BIMORA. Mỗi tập dài 3–5 phút, song ngữ Việt – Anh.'],
  'en':['Where can we watch WONDERBITS?','Episode 1, “ZUMI and the Colors of Sound”, is coming soon on BIMORA’s YouTube channel. Each episode is 3–5 minutes, in Vietnamese and English.']},
]

BORN = [
 ['Bé đặt câu hỏi','Từ một điều gần gũi trong đời thực.','A child asks','About something close to everyday life.'],
 ['Câu hỏi bay đi','Một tia sáng đưa câu hỏi đến Wonderlandia.','The question travels','A spark carries it to Wonderlandia.'],
 ['Hạt ý tưởng','Câu hỏi kết tinh thành một hạt sáng.','The idea seed','The question turns into a glowing seed.'],
 ['Ý tưởng lớn dần','Âm thanh, cảm xúc và hình ảnh nuôi hạt lớn lên.','The idea grows','Sounds, feelings and images help it grow.'],
 ['Wonderbit ra đời','Hình dáng và năng lực sinh ra từ câu hỏi.','A Wonderbit is born','Its shape and power come from the question.'],
 ['Câu chuyện bắt đầu','Khám phá, vấp ngã, thử lại và tìm ra lời giải.','The story begins','Explore, stumble, try again, find the answer.'],
]

EN = {
 'skip':'Skip to the shop','nShop':'Shop','nAge':'By age','nZumi':'Meet ZUMI','nWatch':'Watch','nMom':'For parents','nFaq':'FAQ',
 'cart':'Cart','favs':'Favourites','openCart':'Open cart','close':'Close','play':'Play episode 1',
 'hPill':'Toys and gifts from the WONDERBITS series','hTitle':'Grow your child’s curiosity from <em>one small question</em>',
 'hLead':'In Wonderlandia, every child’s question brings a new friend to life. Bring ZUMI home so you and your child can wonder, play and learn in Vietnamese and English together.',
 'hCta1':'Find a gift by age','hCta2':'Watch episode 1 together','tr1':'Clear ages and materials','tr2':'Vietnamese – English','tr3':'From the animated series',
 'aTitle':'How old is your little one?','aLead':'Pick an age to see what suits them best.',
 'searchL':'Search products','searchP':'Search night light, plush, gifts…','sortL':'Sort','s1':'Featured','s2':'Price: low to high','s3':'Price: high to low','favOnly':'Favourites','clearF':'Clear filters',
 'zEb':'Meet the character','zLead':'The very first Wonderbit of Wonderlandia: one big eye among asymmetric orbit rings, born from a child’s question.',
 'zQ':'Origin question','zQv':'“What if sounds had colors?”','zA':'Power','zAv':'Feels sounds and turns them into colors.','zC':'First challenge','zCv':'Makes too many colors at once and Wonderlandia turns into chaos.','zL':'What ZUMI learns','zLv':'Listening to one sound at a time creates harmony.',
 'bTitle':'How is a Wonderbit born?',
 'wTag':'Episode 1 · 3–5 min · VI – EN','wEb':'Watch together','wTitle':'ZUMI and the Colors of Sound','wLead':'A little one hears a bell, the wind and running water, and wonders: what if sounds had colors? The question flies to Wonderlandia, and ZUMI is born.',
 'w1':'<b>Watch</b> the episode together','w2':'<b>Ask</b>: “What if…?”','w3':'<b>Play</b> on with the ZUMI night light and cards',
 'gEb':'Ready to give','gTitle':'Wonderlandia Gift Box','gLead':'A box that opens like a door to Wonderlandia: the ZUMI night light, the question journal and the bilingual sound cards, plus a card for your child’s “very first question”.',
 'g1':'Birthdays','g2':'Children’s Day 1/6','g3':'Mid-Autumn','g4':'Tet','gBtn':'Add the gift box to cart',
 'mEb':'For parents','mTitle':'Ten minutes a day together',
 'fTitle':'Parents ask, BIMORA answers','fLead':'What parents often want to know before choosing a gift.',
 'qEb':'For little dreamers','qTitle':'Your child’s question could become the next Wonderbit!','qLead':'Help your child write a “What if…?” question. It turns into an idea seed, then you copy it and send it to BIMORA as an idea for future episodes.',
 'qL1':'Your child’s question','qP1':'What if clouds could sing?','qL2':'Child’s name and age (optional)','qP2':'Na, 5 years old','qBtn':'Send to Wonderlandia',
 'ftAbout':'Home of the WONDERBITS animated series and the friends of Wonderlandia.','ftShop':'Shop','ftGift':'Gift box','ftShip':'Delivery and returns','ftContact':'Contact',
 'whoAll':'All','whoL':'Character','giftView':'View the gift box','toTop':'Back to top','kEb':'Meet the character','kLead':'A boy with orange hair and a little sprout on top, a mustard coat and white sneakers. Karou’s story will be told in the WONDERBITS series.','kSoonT':'Blind Box Series 1 is here','kSoon':'16 everyday moments of Karou, plus a secret figure. More Karou items are on the way.','kBtn':'See the blind box','figT':'Karou Series 1 collection','figL':'Tap the figures your child already has. The secret stays hidden until you find it!','kBtn2':'Karou products',
 'ftCopy':'© 2026 BIMORA Little Cosmos · WONDERBITS, Wonderlandia and ZUMI are intellectual property of BIMORA.','cartH':'Your cart','nTales':'Tales','sEb':'Play with ZUMI','sTitle':'Tap to hear colors','sLead':'ZUMI turns sounds into colors. Tap each pad to hear a bell, the wind, the rain and a bird, and see which color each one becomes!','sHint':'Turn your sound on.','scZ':'Play with ZUMI','melT':'Your color melody','melL':'Tap several pads in a row, then press Replay to watch the whole show.','melPlay':'Replay','melClr':'Clear','scK':'Play with Karou','playWith':'Play with','tEb':'Collector line · Wonderlandia Tales','tTitle':'Wonderlandia Tales','tLead':'Each piece captures a moment from Karou and ZUMI’s adventures, with light or motion and a short bilingual story.','prev':'Previous','next':'Next','chatOpen':'Ask ZUMI','chatBtn':'Ask ZUMI','chatTitle':'Ask ZUMI','chatSub':'BIMORA’s helper','chatL':'Your question','chatP':'Ask ZUMI about gifts, prices, delivery…','send':'Send',
}


EN.update({
 'hCta1':'Find a gift in 30 seconds','agGf':'Not sure? Find a gift in 30 seconds','todPrev':'See Wonderlandia at another time of day',
 'wlEb':'World map','wlTitle':'Explore Wonderlandia','wlLead':'Every land was born from a child’s question. Tap a land to see who lives there, what to play and which gifts it holds!','wlHint':'Tap a land','wlMapA':'Map of Wonderlandia',
 'pmEb':'Sound Studio','pmTitle':'Little Sound Studio','pmLead':'Sing, talk or clap, and ZUMI paints the sound into a picture. Low sounds make warm colors, high sounds make cool colors. No mic? Just drag a finger across the canvas.',
 'pmClr':'Start over','pmSave':'Download painting','pmLow':'Low','pmHigh':'High','pmChL':'Listen to one sound at a time','pmChB':'Another challenge',
 'pmPriv':'Sound is processed only on this device. Nothing is recorded or sent anywhere.','pmTip':'Drag your finger on the canvas to paint with sound','pmCvA':'Sound painting canvas',
 'nbEb':'Name Song','nbTitle':'Your child’s name is a song','nbLead':'Every letter is a note and a color. Vietnamese tone marks bend the notes: a rising mark lifts the note, a falling mark lowers it. Type a name to hear ZUMI sing it and get a pattern all of your own.',
 'nbIL':'Child’s name','nbIP':'Your child’s name, e.g. Bông','nbPlay':'Play the song','nbSave':'Download wallpaper','nbShare':'Copy song link',
 'nbPT':'Coming soon: your name pattern on gifts','nbPL':'Pillows, bags and journals printed with your child’s own song pattern. Leave a phone number or email and we will tell you when orders open.',
 'nbNL':'Phone number or email','nbNP':'Phone number or email','nbNB':'Notify me','nbCA':'Name song wallpaper',
 'bedH':'It’s bedtime','bedP':'The lights are on in Wonderlandia. Read “Stargazing Night” with ZUMI, then sleep tight!','bedRead':'Read the tale','bedLater':'Later',
})

EN.update({
 'bxEb':'Build a gift box','bxTitle':'Build your own gift box','bxLead':'Pick any 3 items and we pack them in one box with a ribbon, 10% off. Add a message or a talking card to make it extra special.',
 'bxMsgL':'Card message','bxMsgP':'Message printed on the card (optional)','bxAdd':'Add the gift box to cart','bxVc':'Add a talking card →',
 'vcCardT':'Talking gift card','vcCardS':'Scan to hear the message','vcQRe':'Your QR code appears here','vcEb':'Talking gift card','vcTitle':'Put your voice inside the gift',
 'vcLead':'Mum, Dad or the grandparents record a message right here, up to 30 seconds. We print a QR code on the card in the gift box. Your child scans it to hear the message while ZUMI turns the voice into colorful fireworks.',
 'vcFrom':'From','vcFromP':'e.g. Grandma','vcTo':'Child’s name','vcToP':'e.g. Bông','vcPlay':'Play back','vcSave':'Save card','vs1':'1. Record','vs2':'2. Play back','vs3':'3. Save and get the QR code',
 'vcOk':'Your card is ready!','vcOkL':'It will be attached to your next order and we will print the QR code on the paper card.','vcOpen':'Open the card','vcCopy':'Copy link','vcNew':'Record a new one','vcPriv':'Only people with the QR code or link can hear the message.',
 'bbT':'Open a blind box online','bbL':'Your child gets 3 tries a day. Shake the box, open the lid and see which Karou appears! New figures join the collection above.','bbGo':'Shake and open',
 'tmEb':'Free printables','tmTitle':'ZUMI and Karou coloring pages','tmLead':'Five A4 pages to print: ZUMI and the orbit rings, Karou playing ball, the paper plane, color the sounds and draw your own Wonderbit. Bilingual and lovely in black and white.','tmDl':'Download 5 coloring pages (PDF)','tmOpen':'Open to print',
})

EN.update({
 'hCta2':'Play with ZUMI','nGift':'Gifts','nPlay':'Play with ZUMI','d1':'12 toys and gifts with ZUMI and Karou','d2':'Gift boxes, build your own, talking cards','d3':'5 sound and color games','d4':'Map, characters and tales','doorsA':'Quick links',
 'gTabs':'Gifts','gTabsL':'Ready-made gift boxes, build-your-own boxes and talking gift cards.','tGift':'Wonderlandia Gift Box','tBox':'Build a gift box','tVoice':'Talking card',
 'pTabs':'Play with ZUMI','pTabsL':'Five sound and color games for kids. Pick one to start.','tSnd':'Tap to hear colors','tPm':'Sound Studio','tName':'Name Song','tBb':'Karou blind box','tColor':'Coloring',
 'wTabs':'Wonderlandia','wSub':'Characters and stories','tZumi':'Meet ZUMI','tKarou':'Meet Karou','tWatch':'Episode 1',
 'mTabs':'For parents','mTabsL':'Everyday play tips, gift-buying answers and a place to send your child’s question.','tTips':'Play tips','tFaq':'FAQ','tAsk':'Your child’s question',
 'bnA':'Quick navigation','bnShop':'Shop','bnGift':'Gifts','bnPlay':'Play','bnWorld':'World','bnCart':'Cart','ftFun':'Fun','ageL':'Age',
})


FIGS = [['Chào buổi sáng','Good morning'],['Giờ học bài','Study time'],['Đọc sách','Reading'],['Bữa sáng','Breakfast'],['Uống sữa','Milk time'],['Đá bóng','Playing ball'],['Ăn vặt','Snack time'],['Đến trường','Off to school'],['Tô màu','Coloring'],['Khóc nhè','Teary moment'],['Ngủ gật','Sleepy head'],['Máy bay giấy','Paper airplane'],['Tưới cây','Watering'],['Ngày mưa','Rainy day'],['Bánh ngọt','Treat time'],['Bí mật: Gặp ZUMI','Secret: Meeting ZUMI']]
DATA = {'TALES':[dict(t, svg=SCENES[t['id']]) for t in TALES],'FIGS':FIGS,'SHOP':SHOP,'P':P,'EN':EN,'AGES':AGES,'TIPS':TIPS,'FAQ':FAQ,'BORN':BORN}

LD = {'@context':'https://schema.org','@graph':[
  {'@type':'Organization','name':'BIMORA Little Cosmos','url':SITE+'/','logo':SITE+'/favicon.svg'},
  {'@type':'WebSite','name':'BIMORA Little Cosmos','url':SITE+'/','inLanguage':['vi','en']},
  {'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'item':{'@type':'Product','name':p['vi']['name'],'description':p['vi']['idea'],'image':SITE+'/assets/p/'+p['imgs'][0]+'.webp','brand':{'@type':'Brand','name':'BIMORA Little Cosmos'},'url':SITE+'/san-pham/'+p['id']+'/','offers':{'@type':'Offer','price':p['price'],'priceCurrency':'VND','availability':'https://schema.org/InStock'}}} for i,p in enumerate(P)]}
]}

def money_vi(n): return f'{n:,}'.replace(',', '.') + ' ₫'

def og_image(p, path):
    """Ảnh chia sẻ 1200×630 cho từng sản phẩm (cần Pillow và font trong src/tools/fonts)."""
    from PIL import Image, ImageDraw, ImageFont
    F = HERE / 'tools' / 'fonts'
    im = Image.new('RGB', (1200, 630), '#FFF8F0'); d = ImageDraw.Draw(im)
    d.ellipse((780, -160, 1360, 420), fill='#EFE6FF'); d.ellipse((-120, 470, 220, 810), fill='#E2F5F6')
    ph = Image.open(HERE / 'static' / 'assets' / 'p' / (p['imgs'][0] + '.webp')).convert('RGB')
    s = 560 / ph.height; ph = ph.resize((int(ph.width * s), 560), Image.LANCZOS)
    mask = Image.new('L', ph.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, ph.width, ph.height), 40, fill=255)
    im.paste(ph, (40, 35), mask)
    x0 = 40 + ph.width + 50; w = 1200 - x0 - 50
    fb = lambda sz: ImageFont.truetype(str(F / 'baloo-2.ttf'), sz); fr = lambda sz: ImageFont.truetype(str(F / 'be-vietnam-pro.ttf'), sz)
    d.text((x0, 70), 'BIMORA Little Cosmos', font=fr(26), fill='#6A4BC4')
    words, lines, cur, sz = p['vi']['name'].split(), [], '', 64
    while True:
        lines, cur = [], ''
        for wd in words:
            t = (cur + ' ' + wd).strip()
            if d.textlength(t, font=fb(sz)) <= w: cur = t
            else: lines.append(cur); cur = wd
        lines.append(cur)
        if len(lines) <= 3 or sz <= 44: break
        sz -= 6
    y = 118
    for ln in lines: d.text((x0, y), ln, font=fb(sz), fill='#2B2340'); y += int(sz * 1.08)
    lw = []; cur = ''
    for wd in p['vi']['line'].split():
        t = (cur + ' ' + wd).strip()
        if d.textlength(t, font=fr(26)) <= w: cur = t
        else: lw.append(cur); cur = wd
    lw.append(cur)
    y += 14
    for ln in lw[:3]: d.text((x0, y), ln, font=fr(26), fill='#534A66'); y += 38
    pr = money_vi(p['price']); tw = d.textlength(pr, font=fb(46))
    d.rounded_rectangle((x0, 500, x0 + tw + 48, 572), 36, fill='#2B2340'); d.text((x0 + 24, 506), pr, font=fb(46), fill='#FFFFFF')
    im.save(path, quality=86)

def make_product_pages(js):
    tpl = (HERE / 'product.html').read_text(encoding='utf-8')
    import html, urllib.parse
    E = lambda s: html.escape(str(s), quote=True)
    who = {'zumi': 'ZUMI · WONDERBITS', 'karou': 'Karou · WONDERBITS'}
    (pathlib.Path(OUT) / 'og').mkdir(exist_ok=True)
    for p in P:
        url = SITE + '/san-pham/' + p['id'] + '/'
        og = pathlib.Path(OUT) / 'og' / (p['id'] + '.jpg')
        try: og_image(p, og); ogu = SITE + '/og/' + p['id'] + '.jpg'
        except Exception as e: print('Bỏ qua ảnh chia sẻ', p['id'], e); ogu = SITE + '/og-image.jpg'
        rel = [r for r in P if r['id'] in p['pairs']]
        thumbs = '' if len(p['imgs']) < 2 else '<div class="th">' + ''.join(f'<button data-i="{i}" aria-current="{str(i == 0).lower()}" aria-label="Góc {i + 1}"><img src="/assets/p/{n}-s.webp" width="240" height="300" alt=""></button>' for i, n in enumerate(p['imgs'])) + '</div>'
        relh = ''.join(f'<a class="rc" href="/san-pham/{r["id"]}/" data-rel="{r["id"]}"><img src="/assets/p/{r["imgs"][0]}-s.webp" width="240" height="300" alt="" loading="lazy"><div><b>{E(r["vi"]["name"])}</b><small>{money_vi(r["price"])}</small></div></a>' for r in rel)
        ld = {'@context': 'https://schema.org', '@graph': [
            {'@type': 'Product', 'name': p['vi']['name'], 'alternateName': p['en']['name'], 'description': p['vi']['idea'], 'image': [SITE + '/assets/p/' + n + '.webp' for n in p['imgs']], 'brand': {'@type': 'Brand', 'name': 'BIMORA Little Cosmos'}, 'sku': 'BM-' + p['id'].upper(), 'url': url,
             'offers': {'@type': 'Offer', 'price': p['price'], 'priceCurrency': 'VND', 'availability': 'https://schema.org/InStock', 'url': url}},
            {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Trang chủ', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Cửa hàng', 'item': SITE + '/#cua-hang'}, {'@type': 'ListItem', 'position': 3, 'name': p['vi']['name'], 'item': url}]}]}
        data = {'id': p['id'], 'price': p['price'], 'imgs': p['imgs'], 'url': url, 'p': {'vi': p['vi'], 'en': p['en']}, 'rel': {r['id']: {'price': r['price'], 'vi': {'name': r['vi']['name']}, 'en': {'name': r['en']['name']}} for r in rel}}
        h = tpl
        for k, v in {'NAME': E(p['vi']['name']), 'NAME_EN': E(p['en']['name']), 'DESC': E(p['vi']['line'] + ' ' + p['vi']['idea'])[:300], 'URL': url, 'URLENC': urllib.parse.quote(url, safe=''), 'OG': ogu,
                     'PRICE': money_vi(p['price']), 'PRICENUM': str(p['price']), 'WAS': f'<s>{money_vi(p["was"])}</s>' if p.get('was') else '', 'IMG0': p['imgs'][0], 'THUMBS': thumbs,
                     'WHO': who[p['char']], 'LINE': E(p['vi']['line']), 'IDEA': E(p['vi']['idea']), 'KID': E(p['vi']['kid']), 'MOM': E(p['vi']['mom']), 'AGE': E(p['vi']['age']), 'MAT': E(p['vi']['mat']),
                     'REL': relh, 'LD': js(ld), 'DATA': js(data)}.items():
            h = h.replace('{{' + k + '}}', v)
        assert not re.search(r'\{\{[A-Z0-9_]+\}\}', h), p['id']
        d = pathlib.Path(OUT) / 'san-pham' / p['id']; d.mkdir(parents=True, exist_ok=True)
        (d / 'index.html').write_text(h, encoding='utf-8')


if __name__ == '__main__':
    if os.path.exists(OUT): shutil.rmtree(OUT)
    shutil.copytree(HERE / 'static', OUT)
    js = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
    h = (HERE / 'template.html').read_text(encoding='utf-8')
    defs = (HERE / 'zumi-defs.svg').read_text(encoding='utf-8') + KAROU_SYMBOL
    h = h.replace('{{DEFS}}', defs).replace('{{DATA}}', js(DATA)).replace('{{LD}}', js(LD)).replace('{{SITE}}', SITE)
    assert not re.search(r'\{\{[A-Z]+\}\}', h)
    (pathlib.Path(OUT) / 'index.html').write_text(h, encoding='utf-8')
    open(OUT + '/robots.txt', 'w').write('User-agent: *\nAllow: /\nSitemap: ' + SITE + '/sitemap.xml\n')
    make_product_pages(js)
    urls = [SITE + '/'] + [SITE + '/san-pham/' + p['id'] + '/' for p in P]
    open(OUT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join('<url><loc>' + u + '</loc></url>' for u in urls) + '</urlset>\n')
    chat = {'shop': {k: SHOP[k] for k in ('freeShip','shipFee','shipDays','returnDays','samplePrices','coupons','zalo','phone','email','facebook','youtube','shopee')},
            'products': [{'id': p['id'], 'character': p['char'], 'price_vnd': p['price'], 'was_vnd': p.get('was'), 'vi': p['vi'], 'en': p['en']} for p in P],
            'tales_coming_soon': [{'price_estimate_vnd': t['price'], 'vi': t['vi'], 'en': t['en']} for t in TALES],
            'faq': FAQ, 'karou_blind_box_figures': FIGS,
            'zumi': 'Wonderbit #001, sinh ra từ câu hỏi “What if sounds had colors?”; năng lực: biến âm thanh thành màu sắc; bài học: lắng nghe từng âm thanh một để tạo nên sự hài hoà.',
            'karou': 'Cậu bé tóc cam có túm tóc mầm, áo khoác vàng mù tạt, quần xanh, giày trắng; nhân vật của series WONDERBITS.'}
    fn = HERE.parent / 'netlify' / 'functions'
    fn.mkdir(parents=True, exist_ok=True)
    (fn / 'chat-data.json').write_text(json.dumps(chat, ensure_ascii=False), encoding='utf-8')
    print('Đã build xong:', OUT)
