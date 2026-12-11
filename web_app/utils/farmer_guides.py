"""Farmer-friendly bilingual (English & Hindi) disease explanations and cure steps."""

from __future__ import annotations


FARMER_DISEASE_GUIDES = {
    "Apple_scab": {
        "en": {
            "display_name": "Apple — Leaf Scab (Dark Spot Fungus)",
            "cause_tag": "Fungal Infection",
            "what_is_it": (
                "This is a common fungal infection on apple trees. Tiny fungal spores land on wet leaves "
                "during cool, rainy or misty weather and start growing on the leaf surface."
            ),
            "why_it_happens": (
                "The fungus survives through winter on old fallen leaves under the tree and splashes back "
                "onto fresh spring leaves when it rains."
            ),
            "signs_to_check": (
                "Look for dull olive-green or dark brown velvety spots on leaves. Affected leaves often "
                "turn yellow and drop early, and fruits can later develop rough dark scabs."
            ),
            "steps": {
                "do_today": "Pluck badly spotted leaves and collect any fallen leaves around the base of the tree so the fungus cannot keep spreading.",
                "how_to_treat": "Spray a safe protective apple fungicide (such as sulfur or captan from your local agri-shop) evenly on both sides of the leaves.",
                "prevent_spread": "Trim crowded branches to let sunlight and air dry the leaves faster, and always clear away fallen leaves after harvest.",
            },
        },
        "hi": {
            "display_name": "सेब — पपड़ी दाग रोग (Apple Scab)",
            "cause_tag": "फफूंदी से होने वाला रोग",
            "what_is_it": (
                "यह सेब के पेड़ों में लगने वाला एक आम फफूंदी रोग है। ठंडे, बारिश या नमी वाले मौसम में "
                "फफूंदी के छोटे कण गीली पत्तियों पर बैठकर बढ़ने लगते हैं।"
            ),
            "why_it_happens": (
                "यह फफूंदी पेड़ के नीचे गिरी पुरानी पत्तियों में जीवित रहती है और बारिश के छींटों के साथ "
                "नई पत्तियों पर वापस आ जाती है।"
            ),
            "signs_to_check": (
                "पत्तियों पर हल्के हरे-भूरे या काले मखमली धब्बे दिखते हैं। बाद में पत्तियां पीली पड़कर समय से "
                "पहले झड़ सकती हैं और फलों पर खुरदरे दाग बन सकते हैं।"
            ),
            "steps": {
                "do_today": "जिन पत्तियों पर ज्यादा दाग हैं उन्हें तोड़कर खेत से दूर फेंक दें और पेड़ के नीचे गिरी पत्तियों को साफ करें।",
                "how_to_treat": "नजदीकी कृषि केंद्र से मिली सुरक्षित फफूंदीनाशक दवा (जैसे सल्फर या कैप्टान) का पत्तियों के दोनों तरफ छिड़काव करें।",
                "prevent_spread": "पेड़ की घनी टहनियों की हल्की छंटाई करें ताकि धूप और हवा अंदर जाए और पत्तियां जल्दी सूखें।",
            },
        },
    },
    "Apple_Black_rot": {
        "en": {
            "display_name": "Apple — Black Rot (Frog-Eye Leaf Spot)",
            "cause_tag": "Fungal Infection",
            "what_is_it": (
                "This is a strong fungal disease that attacks apple leaves, bark, and fruits. It causes "
                "dead brown spots on leaves and can rot apples right on the branch."
            ),
            "why_it_happens": (
                "The fungus hides in dried-up dead apples still hanging on the tree and in cracked or "
                "dead twigs, spreading quickly in warm, humid weather."
            ),
            "signs_to_check": (
                "Look for round brown spots with a purple border on leaves (often called 'frog-eye' spots), "
                "and check fruits for brown rotting patches that turn hard and black."
            ),
            "steps": {
                "do_today": "Remove any shriveled black apples hanging on the tree, pick badly spotted leaves, and burn or bury them away from the orchard.",
                "how_to_treat": "Cut out dead or cracked twigs below the damaged area and apply a recommended orchard fungicide during damp weather.",
                "prevent_spread": "Clean your pruning scissors or cutter with spirit/bleach water between trees and keep fallen fruit off the ground.",
            },
        },
        "hi": {
            "display_name": "सेब — काला सड़न रोग (Black Rot)",
            "cause_tag": "फफूंदी से होने वाला रोग",
            "what_is_it": (
                "यह एक गंभीर फफूंदी रोग है जो सेब की पत्तियों, टहनियों और फलों तीनों को नुकसान पहुंचाता है। "
                "इससे पत्तियों पर सूखे धब्बे बनते हैं और फल पेड़ पर ही सड़ने लगते हैं।"
            ),
            "why_it_happens": (
                "यह फफूंदी पेड़ पर लटके सूखे-सड़े फलों और सूखी या फटी हुई टहनियों की छाल में छिपी रहती है "
                "और गर्म व नम मौसम में तेजी से फैलती है।"
            ),
            "signs_to_check": (
                "पत्तियों पर बैंगनी किनारे वाले गोल भूरे धब्बे ('मेंढक की आंख' जैसे निशान) दिखते हैं। "
                "फलों पर भूरे सड़ते हुए दाग बनते हैं जो बाद में काले हो जाते हैं।"
            ),
            "steps": {
                "do_today": "पेड़ पर लटके सूखे काले फलों और ज्यादा खराब पत्तियों को तुरंत तोड़कर बाग से दूर नष्ट कर दें।",
                "how_to_treat": "सूखी व रोगग्रस्त टहनियों को काटकर हटाएं और नमी वाले मौसम में कृषि विशेषज्ञ की बताई फफूंदीनाशक दवा छिड़कें।",
                "prevent_spread": "कटाई करने वाले औजार को दूसरे पेड़ पर लगाने से पहले साफ करें और जमीन पर गिरे फल हटाते रहें।",
            },
        },
    },
    "Apple_Cedar_apple_rust": {
        "en": {
            "display_name": "Apple — Orange Rust Spot (Cedar Apple Rust)",
            "cause_tag": "Fungal Infection",
            "what_is_it": (
                "This is a fungal rust disease that paints bright orange-yellow spots on apple leaves. "
                "Heavy infection weakens the tree and lowers fruit size and quality."
            ),
            "why_it_happens": (
                "Wind carries fungal dust in spring from nearby juniper or cedar trees onto damp apple "
                "leaves after warm spring rains."
            ),
            "signs_to_check": (
                "Look for bright yellow-orange spots on the top of leaves that slowly get tiny black dots "
                "in the center and fuzzy tube-like growths underneath."
            ),
            "steps": {
                "do_today": "Pluck heavily orange-spotted leaves to slow down spread to fresh upper shoots.",
                "how_to_treat": "Use a preventive sulfur or copper-based spray early in the growing season when new buds open.",
                "prevent_spread": "If possible, clear wild cedar/juniper bushes near the orchard, or choose rust-resistant apple varieties for new planting.",
            },
        },
        "hi": {
            "display_name": "सेब — नारंगी रतुआ रोग (Cedar Apple Rust)",
            "cause_tag": "फफूंदी से होने वाला रोग",
            "what_is_it": (
                "यह फफूंदी से होने वाला रतुआ रोग है जिससे सेब की पत्तियों पर चमकदार नारंगी-पीले धब्बे बन जाते हैं। "
                "ज्यादा फैलने पर पेड़ कमजोर होता है और फल छोटे रह जाते हैं।"
            ),
            "why_it_happens": (
                "वसंत की बारिश के बाद हवा के साथ पास के जुनिपर या देवदार जैसे पेड़ों से इस फफूंदी के कण "
                "उड़कर सेब की गीली पत्तियों पर आ जाते हैं।"
            ),
            "signs_to_check": (
                "पत्तियों की ऊपरी सतह पर चमकदार पीले-नारंगी धब्बे दिखते हैं, जिनके बीच में छोटे काले बिंदु "
                "और निचली तरफ हल्के रोएं जैसे उभार बन सकते हैं।"
            ),
            "steps": {
                "do_today": "जिन पत्तियों पर ज्यादा नारंगी धब्बे हैं उन्हें तोड़कर हटा दें ताकि ऊपर की नई पत्तियां बची रहें।",
                "how_to_treat": "नई कोंपलें निकलते समय सुरक्षित सल्फर या तांबा आधारित फफूंदीनाशक दवा का हल्का छिड़काव करें।",
                "prevent_spread": "बगीचे के पास उगी जंगली देवदार/जुनिपर झाड़ियों को साफ रखें और आगे के लिए रोग-रोधी किस्में चुनें।",
            },
        },
    },
    "Apple_healthy": {
        "en": {
            "display_name": "Apple — Healthy Leaf",
            "cause_tag": "Healthy Plant",
            "what_is_it": (
                "Good news! This apple leaf looks clean, strong, and healthy with no signs of fungal spots, "
                "rot, or pest damage."
            ),
            "why_it_happens": (
                "Good sunlight, balanced watering, and proper air circulation are keeping your apple tree in good shape."
            ),
            "signs_to_check": (
                "Even green color with firm leaf edges and no yellow halos, brown patches, or powdery coatings."
            ),
            "steps": {
                "do_today": "No medicine or spray is needed right now. Keep checking other leaves around the tree once a week.",
                "how_to_treat": "Continue normal watering near the root zone and give balanced compost or farmyard manure.",
                "prevent_spread": "Keep the area under the tree clean of fallen debris and trim overly dense branches before monsoon.",
            },
        },
        "hi": {
            "display_name": "सेब — बिल्कुल स्वस्थ पत्ती",
            "cause_tag": "स्वस्थ पौधा",
            "what_is_it": (
                "अच्छी खबर! आपकी सेब की पत्ती पूरी तरह साफ, हरी और स्वस्थ है। इस पर किसी रोग या कीट का "
                "कोई लक्षण नहीं दिख रहा है।"
            ),
            "why_it_happens": (
                "सही धूप, संतुलित सिंचाई और अच्छी हवा के कारण आपका पेड़ स्वस्थ बना हुआ है।"
            ),
            "signs_to_check": (
                "पत्ती एक समान हरी और मजबूत है, और इस पर कोई पीलापन, भूरा धब्बा या सफेद पाउडर नहीं है।"
            ),
            "steps": {
                "do_today": "अभी किसी दवा या छिड़काव की जरूरत नहीं है। हफ्ते में एक बार बाकी पत्तियों की जांच करते रहें।",
                "how_to_treat": "जड़ों के पास नियमित पानी देते रहें और समय पर गोबर की खाद या संतुलित पोषण दें।",
                "prevent_spread": "पेड़ के नीचे साफ-सफाई रखें और बारिश से पहले बहुत घनी टहनियों की हल्की छंटाई कर दें।",
            },
        },
    },
    "Tomato_Bacterial_spot": {
        "en": {
            "display_name": "Tomato — Bacterial Spot",
            "cause_tag": "Bacterial Infection",
            "what_is_it": (
                "This is a bacterial infection that causes small dark spots on tomato leaves, stems, and "
                "young fruits. If unchecked, leaves turn yellow and drop, exposing fruit to sunburn."
            ),
            "why_it_happens": (
                "Bacteria spread fast through rain splash, overhead watering, infected seeds, or when farmers "
                "touch wet plants one after another."
            ),
            "signs_to_check": (
                "Look for tiny dark water-soaked dots that turn brown-black with thin yellow rings around them, "
                "plus raised rough scabs on green tomatoes."
            ),
            "steps": {
                "do_today": "Stop watering from above the leaves and carefully pluck heavily spotted lower leaves when plants are dry.",
                "how_to_treat": "Spray a copper-based bactericide/fungicide from your agri-store (copper works well against bacteria; regular fungal sprays do not).",
                "prevent_spread": "Do not work among plants while leaves are wet with dew or rain, wash hands/tools, and use healthy seeds next season.",
            },
        },
        "hi": {
            "display_name": "टमाटर — जीवाणु धब्बा रोग (Bacterial Spot)",
            "cause_tag": "जीवाणु संक्रमण (बैक्टीरिया)",
            "what_is_it": (
                "यह बैक्टीरिया से फैलने वाला रोग है जो टमाटर की पत्तियों, तनों और छोटे फलों पर काले धब्बे बनाता है। "
                "बढ़ने पर पत्तियां पीली होकर गिरने लगती हैं।"
            ),
            "why_it_happens": (
                "यह रोग बारिश के छींटों, ऊपर से पानी डालने, खराब बीज या गीले पौधों को छूने से एक पौधे से दूसरे "
                "पौधे में तेजी से फैलता है।"
            ),
            "signs_to_check": (
                "पत्तियों पर पानी से भीगे जैसे छोटे काले बिंदु दिखते हैं जिनके चारों तरफ हल्का पीला घेरा होता है। "
                "कच्चे टमाटर पर भी छोटे उभरे हुए दाग आ सकते हैं।"
            ),
            "steps": {
                "do_today": "ऊपर से पानी डालना बंद करें और जब पत्तियां सूखी हों तब ज्यादा खराब निचली पत्तियों को तोड़कर अलग कर दें।",
                "how_to_treat": "नजदीकी कृषि दुकान से तांबा युक्त (कॉपर) दवा लेकर छिड़कें, क्योंकि सामान्य फफूंदी की दवा बैक्टीरिया पर असर नहीं करती।",
                "prevent_spread": "ओस या बारिश में गीले पौधों को न छुएं, औजार साफ रखें और अगली फसल में स्वस्थ प्रमाणित बीज ही लगाएं।",
            },
        },
    },
    "Tomato_Early_blight": {
        "en": {
            "display_name": "Tomato — Early Blight (Ring-Spot Disease)",
            "cause_tag": "Fungal Infection",
            "what_is_it": (
                "This is a very common tomato fungal disease that starts on older leaves near the ground and "
                "slowly climbs upward, drying out foliage and lowering tomato yield."
            ),
            "why_it_happens": (
                "The fungus lives in soil and old plant remains. When rain or irrigation splashes mud onto "
                "lower leaves in warm humid weather, infection begins."
            ),
            "signs_to_check": (
                "Look for dark brown spots with target-like circles inside them, surrounded by a yellow patch, "
                "starting on the lowest, oldest leaves."
            ),
            "steps": {
                "do_today": "Remove the lowest spotted leaves touching or near the soil so spores stop climbing up the plant.",
                "how_to_treat": "Spray neem oil early or a copper/protective garden fungicide from your agri-shop, coating both upper and lower leaf sides.",
                "prevent_spread": "Spread dry straw or mulch on the soil around stems to block mud splash, water at the roots, and rotate crops next season.",
            },
        },
        "hi": {
            "display_name": "टमाटर — अगेती झुलसा रोग (Early Blight)",
            "cause_tag": "फफूंदी से होने वाला रोग",
            "what_is_it": (
                "यह टमाटर का एक बहुत आम फफूंदी रोग है जो पहले जमीन के पास की पुरानी पत्तियों पर शुरू होता है "
                "और धीरे-धीरे ऊपर की पत्तियों को सुखाकर पैदावार कम कर देता है।"
            ),
            "why_it_happens": (
                "यह फफूंदी मिट्टी और पुरानी फसल के अवशेषों में रहती है। गर्म व नम मौसम में पानी या बारिश के साथ "
                "मिट्टी के छींटे निचली पत्तियों पर लगने से यह रोग शुरू होता है।"
            ),
            "signs_to_check": (
                "निचली पत्तियों पर गहरे भूरे गोल धब्बे दिखते हैं जिनमें छल्ले (चक्र) जैसी रेखाएं और चारों तरफ "
                "पीलापन होता है।"
            ),
            "steps": {
                "do_today": "मिट्टी के पास वाली दागदार निचली पत्तियों को तोड़कर खेत से बाहर फेंक दें ताकि रोग ऊपर न बढ़े।",
                "how_to_treat": "शुरुआत में नीम का तेल या कृषि दुकान से मिली सुरक्षित कॉपर/फफूंदीनाशक दवा का पत्तियों के दोनों तरफ छिड़काव करें।",
                "prevent_spread": "पौधों के नीचे सूखी पुआल या घास बिछाएं ताकि मिट्टी के छींटे न उछलें, पानी जड़ों में दें और हर साल फसल बदलकर लगाएं।",
            },
        },
    },
    "Tomato_Late_blight": {
        "en": {
            "display_name": "Tomato — Late Blight (Fast Wet-Rot Blight)",
            "cause_tag": "Fast-Spreading Fungal-Like Rot",
            "what_is_it": (
                "This is a very dangerous and fast-moving tomato disease. In cool, damp, cloudy weather it can "
                "turn healthy plants brown and collapse an entire field within a few days."
            ),
            "why_it_happens": (
                "Airborne spores travel on cool, moist winds and infect wet leaves and stems rapidly during "
                "rain, heavy fog, or prolonged high humidity."
            ),
            "signs_to_check": (
                "Look for large, irregular dark green-black wet-looking patches on leaves, dark streaks on stems, "
                "and white fuzzy mold under the leaf in the morning."
            ),
            "steps": {
                "do_today": "Act immediately: pull out and destroy badly rotted plants (put in a bag or bury away from the field—never compost them).",
                "how_to_treat": "Ask your agri-dealer right away for a blight-specific protective spray to save the remaining healthy tomato plants nearby.",
                "prevent_spread": "Avoid evening watering, keep plants spaced for fast drying, and check neighboring tomato or potato plots daily.",
            },
        },
        "hi": {
            "display_name": "टमाटर — पछेती झुलसा रोग (Late Blight)",
            "cause_tag": "तेजी से फैलने वाला गंभीर झुलसा रोग",
            "what_is_it": (
                "यह टमाटर का सबसे खतरनाक और बहुत तेजी से फैलने वाला रोग है। ठंडे, बादल वाले और नमी भरे मौसम में "
                "यह कुछ ही दिनों में पूरे खेत की फसल को गला सकता है।"
            ),
            "why_it_happens": (
                "बारिश, कोहरे और लगातार नमी के समय इसके कण ठंडी हवा के साथ उड़कर गीली पत्तियों और तनों पर "
                "बहुत तेजी से हमला करते हैं।"
            ),
            "signs_to_check": (
                "पत्तियों पर बड़े काले-भूरे पानी से सने हुए धब्बे, तनों पर काले निशान और सुबह के समय पत्तियों के "
                "नीचे सफेद रुई जैसी परत दिखती है।"
            ),
            "steps": {
                "do_today": "तुरंत कार्रवाई करें: बहुत ज्यादा गल चुके पौधों को उखाड़कर खेत से दूर गाड़ दें या जला दें (खाद के गड्ढे में न डालें)।",
                "how_to_treat": "पास के स्वस्थ पौधों को बचाने के लिए तुरंत कृषि केंद्र से पछेती झुलसा की खास फफूंदीनाशक दवा लाकर छिड़काव करें।",
                "prevent_spread": "शाम के समय सिंचाई न करें, पौधों के बीच हवा के लिए जगह रखें और पास के टमाटर व आलू के पौधों की रोज जांच करें।",
            },
        },
    },
    "Tomato_Leaf_Mold": {
        "en": {
            "display_name": "Tomato — Leaf Mold (Yellow Top, Olive Mold Under)",
            "cause_tag": "Fungal Infection",
            "what_is_it": (
                "This fungal problem thrives in damp, still air—especially inside polyhouses, greenhouses, or "
                "densely planted tomato rows. It weakens leaves and slows fruit ripening."
            ),
            "why_it_happens": (
                "High humidity above 80% and poor air flow let fungal spores grow easily on the shaded "
                "underside of tomato leaves."
            ),
            "signs_to_check": (
                "Look for pale yellow blotches on the top of older leaves, and flip the leaf over to check "
                "for olive-green or gray velvety mold underneath."
            ),
            "steps": {
                "do_today": "Pluck badly yellowed lower leaves carefully and open polyhouse side vents or space out crowded stems to let fresh air flow.",
                "how_to_treat": "Spray a recommended copper or sulfur fungicide, making sure the spray reaches the underside of the leaves.",
                "prevent_spread": "Water only at the soil in the morning so humidity drops before nightfall, and avoid crowding plants.",
            },
        },
        "hi": {
            "display_name": "टमाटर — पत्ती फफूंद रोग (Leaf Mold)",
            "cause_tag": "फफूंदी से होने वाला रोग",
            "what_is_it": (
                "यह फफूंदी रोग नमी और बंद हवा वाली जगह—खासकर पॉलीहाउस या बहुत घनी लगाई गई टमाटर की फसल में "
                "फैलता है। इससे पत्तियां कमजोर पड़ती हैं और फल कम पकते हैं।"
            ),
            "why_it_happens": (
                "जब हवा में नमी बहुत ज्यादा होती है और पौधों के बीच हवा नहीं चलती, तो पत्ती के निचले हिस्से में "
                "फफूंदी तेजी से उग आती है।"
            ),
            "signs_to_check": (
                "पत्ती के ऊपर हल्के पीले चकत्ते दिखते हैं और पत्ती को पलटकर देखने पर नीचे जैतूनी-हरे या स्लेटी "
                "रंग की मखमली फफूंदी दिखाई देती है।"
            ),
            "steps": {
                "do_today": "ज्यादा पीली हो चुकी निचली पत्तियों को तोड़कर हटा दें और पौधों के बीच हवा आने-जाने की जगह बनाएं।",
                "how_to_treat": "कृषि विशेषज्ञ की सलाह से कॉपर या सल्फर दवा का छिड़काव इस तरह करें कि दवा पत्ती के नीचे भी लगे।",
                "prevent_spread": "सुबह के समय केवल जड़ों में पानी दें ताकि शाम तक नमी सूख जाए, और पॉलीहाउस में हवा का निकास खुला रखें।",
            },
        },
    },
    "Tomato_Septoria_leaf_spot": {
        "en": {
            "display_name": "Tomato — Septoria Leaf Spot (Small Gray-Center Dots)",
            "cause_tag": "Fungal Infection",
            "what_is_it": (
                "This fungal disease causes dozens of small round spots on lower tomato leaves. Although it "
                "rarely damages the fruit directly, losing too many leaves leaves tomatoes sunburned and weak."
            ),
            "why_it_happens": (
                "Spores survive on old tomato weeds and stems in the soil, splashing upward during rain or "
                "overhead watering in warm weather."
            ),
            "signs_to_check": (
                "Look for many small, round spots (about match-head size) with dark brown edges and pale gray "
                "or white centers on the lower leaves."
            ),
            "steps": {
                "do_today": "Pinch off the spotted lower leaves and clear any wild nightshade weeds around the field border.",
                "how_to_treat": "Apply a protective copper or garden fungicide every 7–10 days while wet weather continues.",
                "prevent_spread": "Mulch the soil around plants, stake plants upright off the dirt, and avoid planting tomatoes in the exact same spot next year.",
            },
        },
        "hi": {
            "display_name": "टमाटर — सेप्टोरिया धब्बा रोग (Septoria Leaf Spot)",
            "cause_tag": "फफूंदी से होने वाला रोग",
            "what_is_it": (
                "इस फफूंदी रोग में निचली पत्तियों पर बहुत सारे छोटे-छोटे गोल धब्बे बनते हैं। यह सीधे फल को कम खराब "
                "करता है, लेकिन पत्तियां झड़ने से पौधा कमजोर हो जाता है।"
            ),
            "why_it_happens": (
                "फफूंदी मिट्टी में पड़े पुराने पौधों के कचरे में रहती है और बारिश या सिंचाई के छींटों के साथ "
                "निचली पत्तियों पर चढ़ जाती है।"
            ),
            "signs_to_check": (
                "निचली पत्तियों पर माचिस की तीली के सिरे जैसे कई छोटे गोल धब्बे दिखते हैं जिनका किनारा गहरा भूरा "
                "और बीच का हिस्सा हल्का सफेद या स्लेटी होता है।"
            ),
            "steps": {
                "do_today": "धब्बों वाली निचली पत्तियों को तोड़कर अलग कर दें और खेत के आसपास उगे खरपतवार साफ करें।",
                "how_to_treat": "नमी या बारिश के दिनों में 7 से 10 दिन के अंतर पर कॉपर या उपयुक्त फफूंदीनाशक का छिड़काव करें।",
                "prevent_spread": "पौधों को लकड़ी का सहारा देकर ऊपर उठाएं, जमीन पर सूखी घास बिछाएं और अगले साल उसी जमीन पर टमाटर न लगाएं।",
            },
        },
    },
    "Tomato_Spider_mites": {
        "en": {
            "display_name": "Tomato — Spider Mites (Tiny Sap-Sucking Pests)",
            "cause_tag": "Tiny Pest (Not a Fungus)",
            "what_is_it": (
                "This is NOT a fungus—it is caused by tiny spider-like mites feeding on the underside of "
                "leaves and sucking out plant sap. Heavy attacks dry out leaves like bronze paper."
            ),
            "why_it_happens": (
                "Spider mites multiply very fast during hot, dry, dusty weather—especially when plants are "
                "thirsty or dusty along field edges."
            ),
            "signs_to_check": (
                "Look for thousands of tiny yellow or pale pinprick dots on top of leaves, bronze curling, and "
                "very fine cobweb threads on the underside."
            ),
            "steps": {
                "do_today": "Spray plain water gently onto the undersides of leaves to wash away webs and mites, and remove badly dried leaves.",
                "how_to_treat": "Spray neem oil or insecticidal soap thoroughly under the leaves (ordinary fungal sprays will not kill mites).",
                "prevent_spread": "Keep plants well-watered during hot dry spells and reduce dust around the tomato beds.",
            },
        },
        "hi": {
            "display_name": "टमाटर — लाल मकड़ी / माइट्स का प्रकोप (Spider Mites)",
            "cause_tag": "छोटे रस चूसने वाले कीट (फफूंदी नहीं)",
            "what_is_it": (
                "यह कोई फफूंदी रोग नहीं है—बल्कि बहुत छोटे मकड़ी जैसे कीट पत्ती के नीचे बैठकर रस चूसते हैं। "
                "ज्यादा प्रकोप होने पर पत्तियां तांबे जैसी सूखकर झड़ जाती हैं।"
            ),
            "why_it_happens": (
                "गर्म, सूखे और धूल भरे मौसम में—खासकर जब पौधों को पानी की कमी हो—ये कीट बहुत तेजी से बढ़ते हैं।"
            ),
            "signs_to_check": (
                "पत्ती के ऊपर हजारों छोटे-छोटे पीले बिंदु दिखते हैं, पत्ती सूखी व फीकी पड़ती है और पत्ती के नीचे "
                "बहुत बारीक मकड़ी जैसा जाला नजर आ सकता है।"
            ),
            "steps": {
                "do_today": "पत्तियों के निचले हिस्से पर साफ पानी की हल्की धार से धुलाई करें ताकि जाले और कीट बह जाएं, और बहुत सूखी पत्तियां हटा दें।",
                "how_to_treat": "पत्तियों के नीचे नीम का तेल या कीटनाशक साबुन का घोल छिड़कें (ध्यान रहे: फफूंदी की दवा से माइट्स नहीं मरते)।",
                "prevent_spread": "गर्म मौसम में पौधों की सिंचाई समय पर करें और खेत के किनारों पर धूल उड़ने से बचाएं।",
            },
        },
    },
    "Tomato_Target_Spot": {
        "en": {
            "display_name": "Tomato — Target Spot",
            "cause_tag": "Fungal Infection",
            "what_is_it": (
                "This is a fungal leaf spot disease that creates bullseye-shaped lesions on leaves and can "
                "also cause sunken brown spots on tomatoes if it spreads up the plant."
            ),
            "why_it_happens": (
                "Warm, wet, humid conditions and crowded foliage trap moisture on leaves for many hours, "
                "allowing spores to grow and spread."
            ),
            "signs_to_check": (
                "Look for round brown spots with faint light-and-dark rings (like an archery target) that may "
                "merge together and make leaves turn yellow and fall."
            ),
            "steps": {
                "do_today": "Remove badly spotted lower leaves and clear old plant debris from around the stems.",
                "how_to_treat": "Spray a protective garden fungicide recommended by your local agri-dealer, covering lower and middle leaves well.",
                "prevent_spread": "Water only at the soil in the morning, space plants properly, and prune extra lower shoots for airflow.",
            },
        },
        "hi": {
            "display_name": "टमाटर — टारगेट स्पॉट रोग (Target Spot)",
            "cause_tag": "फफूंदी से होने वाला रोग",
            "what_is_it": (
                "यह फफूंदी से होने वाला रोग है जो पत्तियों पर निशाने (गोल चक्र) जैसे भूरे धब्बे बनाता है। "
                "बढ़ने पर यह पत्तियों को सुखा देता है और फलों पर भी गहरे धब्बे कर सकता है।"
            ),
            "why_it_happens": (
                "गर्म और ज्यादा नमी वाले मौसम में, जब घने पौधों की पत्तियां लंबे समय तक गीली रहती हैं, तब यह "
                "रोग तेजी से फैलता है।"
            ),
            "signs_to_check": (
                "पत्तियों पर हल्के और गहरे गोल छल्लों वाले भूरे धब्बे दिखते हैं, जो आपस में जुड़कर पूरी पत्ती "
                "को पीला करके गिरा देते हैं।"
            ),
            "steps": {
                "do_today": "नीचे की ज्यादा दाग वाली पत्तियों को तोड़कर अलग करें और तने के पास गिरा कचरा साफ कर दें।",
                "how_to_treat": "कृषि दुकान से मिली उपयुक्त फफूंदीनाशक दवा का निचली और बीच की पत्तियों पर अच्छी तरह छिड़काव करें।",
                "prevent_spread": "सुबह जड़ों के पास सिंचाई करें, पौधों के बीच दूरी बनाए रखें और नीचे की फालतू टहनियां छांटें।",
            },
        },
    },
    "Tomato_Yellow_Leaf_Curl_Virus": {
        "en": {
            "display_name": "Tomato — Yellow Leaf Curl Virus",
            "cause_tag": "Virus Spread by Whiteflies",
            "what_is_it": (
                "This is a serious plant virus—NOT a fungus—so fungal sprays cannot cure an infected plant. "
                "It stunts growth and stops flowers from turning into tomatoes."
            ),
            "why_it_happens": (
                "Tiny whiteflies carry the virus from sick plants or weeds and pass it to healthy tomato "
                "plants when they feed on the leaves."
            ),
            "signs_to_check": (
                "New top leaves look small, thick, cupped/curled upward like spoons, with bright yellow edges, "
                "and the whole plant looks bushy and stunted."
            ),
            "steps": {
                "do_today": "Gently pull out and destroy heavily curled young plants immediately so whiteflies do not carry the virus to healthy neighbors.",
                "how_to_treat": "There is no spray to cure the virus inside the plant; instead, control whiteflies right away using yellow sticky traps and neem oil.",
                "prevent_spread": "Keep weeds cleared around the field, protect young seedlings with fine insect mesh, and choose virus-tolerant tomato seeds.",
            },
        },
        "hi": {
            "display_name": "टमाटर — पत्ता मरोड़ पीला वायरस (Yellow Leaf Curl Virus)",
            "cause_tag": "सफेद मक्खी से फैलने वाला वायरस",
            "what_is_it": (
                "यह एक गंभीर वायरस रोग है—फफूंदी नहीं—इसलिए फफूंदी की दवा से यह ठीक नहीं होता। इससे पौधे "
                "की बढ़वार रुक जाती है और फूल-फल नहीं बनते।"
            ),
            "why_it_happens": (
                "छोटी सफेद मक्खियां (Whitefly) बीमार पौधों या खरपतवार से रस चूसकर इस वायरस को स्वस्थ पौधों "
                "तक पहुंचाती हैं।"
            ),
            "signs_to_check": (
                "ऊपर की नई पत्तियां छोटी, मोटी और कटोरी की तरह ऊपर मुड़ी हुई दिखती हैं, किनारे पीले पड़ जाते हैं "
                "और पूरा पौधा बौना रह जाता है।"
            ),
            "steps": {
                "do_today": "बीमार मुड़े हुए पौधों को तुरंत उखाड़कर खेत से दूर गाड़ दें ताकि सफेद मक्खी यह वायरस बाकी पौधों में न फैलाए।",
                "how_to_treat": "वायरस ठीक करने की कोई दवा नहीं है; बाकी फसल बचाने के लिए पीले चिपचिपे कार्ड (Sticky Trap) लगाएं और नीम तेल का छिड़काव करें।",
                "prevent_spread": "खेत के आसपास के खरपतवार साफ रखें, नर्सरी के पौधों को बारीक जाली से ढकें और अगली बार वायरस-रोधी किस्म लगाएं।",
            },
        },
    },
    "Tomato_mosaic_virus": {
        "en": {
            "display_name": "Tomato — Mosaic Virus (Mottled Leaf Disease)",
            "cause_tag": "Plant Virus (Spreads by Touch)",
            "what_is_it": (
                "This is a contagious plant virus that causes patchy light-and-dark green patterns on leaves. "
                "It weakens the plant, twists young leaves, and reduces tomato quality."
            ),
            "why_it_happens": (
                "Unlike many viruses, this one spreads very easily by touch—through hands, pruning knives, "
                "clothing, infected seeds, or tobacco products handled before touching plants."
            ),
            "signs_to_check": (
                "Look for a patchwork pattern of pale yellow-green and dark green on leaves, sometimes with "
                "fern-like narrow or twisted leaf tips."
            ),
            "steps": {
                "do_today": "Wash your hands thoroughly with soap and water and disinfect tools before touching healthy tomato plants; remove clearly infected plants.",
                "how_to_treat": "Chemical sprays cannot cure a plant virus. Focus on isolating/removing sick plants so the rest of the row stays productive.",
                "prevent_spread": "Never smoke or handle tobacco near tomato seedlings without washing hands, disinfect stakes/tools, and plant resistant varieties.",
            },
        },
        "hi": {
            "display_name": "टमाटर — मोजेक वायरस रोग (चित्तीदार पत्ती रोग)",
            "cause_tag": "छूने से फैलने वाला वायरस",
            "what_is_it": (
                "यह एक संक्रामक वायरस रोग है जिससे पत्तियों पर हल्के और गहरे हरे रंग के चित्तीदार निशान पड़ जाते हैं। "
                "इससे पौधा कमजोर होता है और फल कम व छोटे लगते हैं।"
            ),
            "why_it_happens": (
                "यह वायरस छूने से बहुत आसानी से फैलता है—जैसे हाथों, कैंची/चाकू, कपड़ों, खराब बीज या तंबाकू छूने "
                "के बाद पौधों को हाथ लगाने से।"
            ),
            "signs_to_check": (
                "पत्तियों पर हल्के पीले-हरे और गहरे हरे रंग की चित्ती (मोजेक) दिखती है और कई बार नई पत्तियां "
                "पतली या मुड़ी हुई नजर आती हैं।"
            ),
            "steps": {
                "do_today": "स्वस्थ पौधों को छूने से पहले हाथ साबुन से अच्छी तरह धोएं, औजार साफ करें और बीमार पौधे को खेत से अलग कर दें।",
                "how_to_treat": "किसी भी छिड़काव से पौधे के अंदर का वायरस खत्म नहीं होता; इसलिए बीमार पौधों को हटाकर बाकी पौधों को बचाना ही सही उपाय है।",
                "prevent_spread": "पौधों के पास तंबाकू/बीड़ी का उपयोग करने के बाद हाथ धोए बिना काम न करें और रोग-रोधी टमाटर बीज लगाएं।",
            },
        },
    },
    "Tomato_healthy": {
        "en": {
            "display_name": "Tomato — Healthy Leaf",
            "cause_tag": "Healthy Plant",
            "what_is_it": (
                "Good news! This tomato leaf looks fresh, deep green, and healthy with no signs of blight, "
                "spots, mites, or virus curling."
            ),
            "why_it_happens": (
                "Consistent root watering, clean soil, and good spacing are keeping your tomato crop healthy."
            ),
            "signs_to_check": (
                "Uniform rich green leaves with flat leaflets and no dark rings, yellow halos, or fine webbing."
            ),
            "steps": {
                "do_today": "No spray or treatment is needed. Keep checking lower leaves once or twice a week, especially after rain.",
                "how_to_treat": "Water steadily near the roots (avoid wetting leaves) and add balanced organic compost when flowering starts.",
                "prevent_spread": "Keep weeds cleared, mulch soil around stems, and stake plants so lower leaves stay off wet dirt.",
            },
        },
        "hi": {
            "display_name": "टमाटर — बिल्कुल स्वस्थ पत्ती",
            "cause_tag": "स्वस्थ पौधा",
            "what_is_it": (
                "अच्छी खबर! आपकी टमाटर की पत्ती ताजी, गहरी हरी और पूरी तरह स्वस्थ है। इस पर किसी झुलसा, धब्बे, "
                "कीट या वायरस का कोई लक्षण नहीं है।"
            ),
            "why_it_happens": (
                "जड़ों में सही सिंचाई, साफ मिट्टी और पौधों के बीच अच्छी दूरी के कारण फसल स्वस्थ है।"
            ),
            "signs_to_check": (
                "पत्तियां एक जैसी हरी और सीधी हैं; उन पर कोई काले गोल धब्बे, पीलापन या जाला नहीं है।"
            ),
            "steps": {
                "do_today": "अभी किसी दवा या छिड़काव की जरूरत नहीं है। खासकर बारिश के बाद हफ्ते में 1-2 बार निचली पत्तियां देखते रहें।",
                "how_to_treat": "पानी हमेशा जड़ों के पास दें (पत्तियों को गीला न करें) और फूल आते समय अच्छी जैविक खाद दें।",
                "prevent_spread": "खेत से खरपतवार साफ रखें, मिट्टी पर सूखी घास बिछाएं और पौधों को सहारा दें ताकि पत्तियां मिट्टी से न लगें।",
            },
        },
    },
    "unknown": {
        "en": {
            "display_name": "Unclear Leaf Result",
            "cause_tag": "Needs Better Photo",
            "what_is_it": "We could not clearly identify this leaf disease from the uploaded photo.",
            "why_it_happens": "The photo may be blurry, too dark, far away, or from a crop other than Apple or Tomato.",
            "signs_to_check": "Take a close, clear photo of one single Apple or Tomato leaf in bright daylight.",
            "steps": {
                "do_today": "Retake a sharp photo showing one flat leaf filling most of the screen.",
                "how_to_treat": "Do not spray chemicals without confirming the problem first.",
                "prevent_spread": "Check nearby leaves and consult your local agriculture center if spots are spreading.",
            },
        },
        "hi": {
            "display_name": "पत्ती की पहचान साफ नहीं हो पाई",
            "cause_tag": "साफ फोटो की जरूरत",
            "what_is_it": "इस फोटो से पत्ती के रोग की सही पहचान नहीं हो सकी।",
            "why_it_happens": "फोटो धुंधली, कम रोशनी में, बहुत दूर से ली गई हो सकती है या यह सेब/टमाटर की पत्ती नहीं है।",
            "signs_to_check": "दिन की रोशनी में सेब या टमाटर की एक पत्ती की पास से साफ फोटो लें।",
            "steps": {
                "do_today": "पूरी स्क्रीन पर एक साफ पत्ती दिखाते हुए दोबारा फोटो खींचें।",
                "how_to_treat": "सही पहचान हुए बिना किसी रासायनिक दवा का छिड़काव न करें।",
                "prevent_spread": "यदि धब्बे बढ़ रहे हैं तो नजदीकी कृषि विज्ञान केंद्र या विशेषज्ञ से सलाह लें।",
            },
        },
    },
}


INTENSITY_LABELS = {
    "None": {
        "tier": "healthy",
        "level": 1,
        "en": {
            "badge": "Safe · Healthy",
            "headline": "No Disease Found",
            "note": "Your leaf looks healthy. No urgent treatment needed.",
        },
        "hi": {
            "badge": "सुरक्षित · स्वस्थ",
            "headline": "कोई रोग नहीं मिला",
            "note": "आपकी पत्ती स्वस्थ है। अभी किसी इलाज की जरूरत नहीं है।",
        },
    },
    "Moderate": {
        "tier": "mild",
        "level": 2,
        "en": {
            "badge": "Mild / Moderate",
            "headline": "Moderate Intensity — Treat This Week",
            "note": "Caught in time. Easy to control if you remove bad leaves and treat within a few days.",
        },
        "hi": {
            "badge": "हल्का / मध्यम असर",
            "headline": "मध्यम गंभीरता — इसी हफ्ते इलाज करें",
            "note": "समय पर पहचान हो गई है। खराब पत्तियां हटाकर कुछ दिनों में इलाज करने से यह आसानी से रुक सकता है।",
        },
    },
    "High": {
        "tier": "serious",
        "level": 3,
        "en": {
            "badge": "Serious · High Risk",
            "headline": "High Intensity — Act Within 1–2 Days",
            "note": "This disease spreads quickly and can weaken the whole plant if left untreated.",
        },
        "hi": {
            "badge": "गंभीर · तेज फैलाव",
            "headline": "तेज गंभीरता — 1 से 2 दिन में कदम उठाएं",
            "note": "यह रोग तेजी से फैलता है और समय पर ध्यान न देने पर पूरे पौधे को नुकसान पहुंचा सकता है।",
        },
    },
    "Critical": {
        "tier": "urgent",
        "level": 4,
        "en": {
            "badge": "Very Urgent · Critical",
            "headline": "Very Urgent — Act Today",
            "note": "Very destructive disease. Inspect neighboring plants today and act immediately to protect your crop.",
        },
        "hi": {
            "badge": "अति गंभीर · तुरंत कार्रवाई",
            "headline": "अति गंभीर — आज ही कार्रवाई करें",
            "note": "यह बहुत नुकसानदायक रोग है। फसल बचाने के लिए आज ही आसपास के पौधों की जांच कर तुरंत उपाय करें।",
        },
    },
    "Unknown": {
        "tier": "mild",
        "level": 2,
        "en": {
            "badge": "Check Needed",
            "headline": "Intensity Could Not Be Measured",
            "note": "Please upload a clear Apple or Tomato leaf photo.",
        },
        "hi": {
            "badge": "जांच जरूरी",
            "headline": "गंभीरता मापी नहीं जा सकी",
            "note": "कृपया सेब या टमाटर की साफ पत्ती की फोटो डालें।",
        },
    },
}


def _describe_damage(affected_area_pct: float, is_healthy: bool) -> dict:
    if is_healthy or affected_area_pct <= 0:
        return {
            "en": "No visible leaf damage detected (0% damaged area).",
            "hi": "पत्ती पर कोई नुकसान या धब्बा नहीं दिखा (0% प्रभावित हिस्सा)।",
        }
    if affected_area_pct < 15.0:
        band_en, band_hi = "Light spread", "हल्का फैलाव"
    elif affected_area_pct < 35.0:
        band_en, band_hi = "Medium spread", "मध्यम फैलाव"
    else:
        band_en, band_hi = "Heavy spread", "ज्यादा फैलाव"

    return {
        "en": f"About {affected_area_pct:.0f}% of this leaf shows damage ({band_en}).",
        "hi": f"इस पत्ती के लगभग {affected_area_pct:.0f}% हिस्से में रोग का असर दिख रहा है ({band_hi})।",
    }


SPOKEN_SUMMARIES = {
    "Apple_scab": {
        "en": "This apple leaf has Apple Scab, a fungal spot infection. {intensity_phrase} Remove badly spotted leaves today and spray a protective sulfur or apple fungicide on both sides.",
        "hi": "आपकी सेब की पत्ती में पपड़ी दाग रोग दिख रहा है, जो फफूंदी से होता है। {intensity_phrase} आज ही ज्यादा दाग वाली पत्तियां तोड़कर हटा दें और सुरक्षित फफूंदीनाशक दवा का छिड़काव करें।",
    },
    "Apple_Black_rot": {
        "en": "This apple leaf shows Black Rot, a serious fungal infection. {intensity_phrase} Remove any dried black fruits and spotted leaves right away, and trim dead twigs.",
        "hi": "आपकी सेब की पत्ती में काला सड़न रोग है, जो एक गंभीर फफूंदी रोग है। {intensity_phrase} पेड़ पर लटके काले सूखे फल और दागदार पत्तियां तुरंत हटा दें और सूखी टहनियां काट दें।",
    },
    "Apple_Cedar_apple_rust": {
        "en": "This apple leaf has Orange Rust Spot, a fungal infection carried by wind. {intensity_phrase} Pick off heavily orange-spotted leaves and use a gentle sulfur spray early in the season.",
        "hi": "आपकी सेब की पत्ती में नारंगी रतुआ रोग दिख रहा है। {intensity_phrase} ज्यादा नारंगी धब्बों वाली पत्तियां हटा दें और सुरक्षित सल्फर या तांबा वाली दवा का छिड़काव करें।",
    },
    "Apple_healthy": {
        "en": "Good news. Your apple leaf looks completely healthy with no signs of disease. No spray is needed right now, just continue regular root watering and weekly checks.",
        "hi": "अच्छी खबर है। आपकी सेब की पत्ती पूरी तरह स्वस्थ है और इस पर कोई रोग नहीं है। अभी किसी दवा की जरूरत नहीं है, बस नियमित पानी और देखभाल जारी रखें।",
    },
    "Tomato_Bacterial_spot": {
        "en": "This tomato leaf has Bacterial Spot, which spreads quickly through water splashes. {intensity_phrase} Stop overhead watering, pluck spotted lower leaves when dry, and use a copper spray.",
        "hi": "आपकी टमाटर की पत्ती में जीवाणु धब्बा रोग दिख रहा है। {intensity_phrase} ऊपर से पानी डालना बंद करें, सूखी होने पर खराब निचली पत्तियां हटाएं और तांबा युक्त दवा का छिड़काव करें।",
    },
    "Tomato_Early_blight": {
        "en": "This tomato leaf shows Early Blight, a common fungal ring spot that starts on lower leaves. {intensity_phrase} Remove spotted lower leaves today, mulch the soil, and spray neem oil or a copper spray.",
        "hi": "आपकी टमाटर की पत्ती में अगेती झुलसा रोग दिख रहा है। {intensity_phrase} आज ही नीचे की दागदार पत्तियां तोड़ दें, मिट्टी पर सूखी घास बिछाएं और नीम तेल या कॉपर दवा का छिड़काव करें।",
    },
    "Tomato_Late_blight": {
        "en": "Warning. This tomato leaf shows Late Blight, a fast-spreading rot that can damage the whole crop in days. {intensity_phrase} Remove badly rotted plants immediately and spray a blight fungicide today.",
        "hi": "सावधान। आपकी टमाटर की पत्ती में पछेती झुलसा रोग है, जो कुछ ही दिनों में पूरी फसल को खराब कर सकता है। {intensity_phrase} ज्यादा गले हुए पौधों को तुरंत उखाड़कर दूर हटा दें और आज ही झुलसा की दवा छिड़कें।",
    },
    "Tomato_Leaf_Mold": {
        "en": "This tomato leaf has Leaf Mold caused by damp, still air. {intensity_phrase} Remove yellowed lower leaves, improve air flow around the plants, and spray under the leaves with copper or sulfur.",
        "hi": "आपकी टमाटर की पत्ती में पत्ती फफूंद रोग है, जो ज्यादा नमी और बंद हवा से बढ़ता है। {intensity_phrase} पीली निचली पत्तियां हटाएं, पौधों के बीच हवा की जगह बनाएं और पत्ती के नीचे दवा छिड़कें।",
    },
    "Tomato_Septoria_leaf_spot": {
        "en": "This tomato leaf shows Septoria Leaf Spot, small round spots on lower foliage. {intensity_phrase} Pinch off the spotted lower leaves, clear nearby weeds, and apply a protective copper spray.",
        "hi": "आपकी टमाटर की पत्ती में सेप्टोरिया धब्बा रोग दिख रहा है। {intensity_phrase} निचली दागदार पत्तियां तोड़कर हटाएं, खेत के खरपतवार साफ करें और कॉपर फफूंदीनाशक का छिड़काव करें।",
    },
    "Tomato_Spider_mites": {
        "en": "This tomato leaf is being damaged by tiny Spider Mites, not a fungus. {intensity_phrase} Wash the underside of leaves gently with water and spray neem oil or insecticidal soap underneath.",
        "hi": "आपकी टमाटर की पत्ती को छोटे लाल मकड़ी कीट नुकसान पहुंचा रहे हैं, यह फफूंदी नहीं है। {intensity_phrase} पत्तियों के नीचे साफ पानी से धुलाई करें और नीचे की तरफ नीम का तेल छिड़कें।",
    },
    "Tomato_Target_Spot": {
        "en": "This tomato leaf has Target Spot, a fungal infection favored by warm wet weather. {intensity_phrase} Remove spotted lower leaves, water only at the soil in the morning, and apply a protective spray.",
        "hi": "आपकी टमाटर की पत्ती में टारगेट स्पॉट रोग दिख रहा है। {intensity_phrase} नीचे की दाग वाली पत्तियां हटाएं, सुबह जड़ों के पास पानी दें और फफूंदीनाशक दवा का छिड़काव करें।",
    },
    "Tomato_Yellow_Leaf_Curl_Virus": {
        "en": "This tomato leaf shows Yellow Leaf Curl Virus, which is spread by tiny whiteflies. {intensity_phrase} Remove badly curled plants early so the virus does not spread, and use yellow sticky traps with neem oil.",
        "hi": "आपकी टमाटर की पत्ती में पत्ता मरोड़ पीला वायरस दिख रहा है, जिसे सफेद मक्खी फैलाती है। {intensity_phrase} बहुत मुड़े हुए बीमार पौधों को तुरंत हटा दें और सफेद मक्खी रोकने के लिए पीले चिपचिपे कार्ड व नीम तेल लगाएं।",
    },
    "Tomato_mosaic_virus": {
        "en": "This tomato leaf shows Mosaic Virus, which spreads very easily by touch. {intensity_phrase} Wash your hands and tools with soap before touching healthy plants, and isolate infected plants.",
        "hi": "आपकी टमाटर की पत्ती में मोजेक वायरस रोग दिख रहा है, जो छूने से फैलता है। {intensity_phrase} स्वस्थ पौधों को छूने से पहले हाथ और औजार साबुन से धोएं और बीमार पौधे को अलग कर दें।",
    },
    "Tomato_healthy": {
        "en": "Good news. Your tomato leaf looks fresh and completely healthy. No medicine is needed right now, just keep watering near the roots and check lower leaves weekly.",
        "hi": "अच्छी खबर है। आपकी टमाटर की पत्ती ताजी और पूरी तरह स्वस्थ है। अभी किसी दवा की जरूरत नहीं है, बस जड़ों में पानी देते रहें और हफ्ते में एक बार पत्तियों की जांच करें।",
    },
    "unknown": {
        "en": "The leaf photo is not clear enough to identify a disease safely. Please take a close, bright photo of one single apple or tomato leaf and try again.",
        "hi": "यह फोटो पत्ती की सही पहचान करने के लिए साफ नहीं है। कृपया दिन की रोशनी में सेब या टमाटर की एक पत्ती की पास से साफ फोटो लेकर दोबारा जांच करें।",
    },
}


def _spoken_intensity_phrase(severity: str, affected_area_pct: float) -> dict:
    pct_int = round(affected_area_pct)
    if severity == "Moderate":
        en = f"Its intensity is moderate, with about {pct_int} percent of the leaf affected." if pct_int > 0 else "Its intensity is moderate."
        hi = f"इसका असर अभी मध्यम है और पत्ती का लगभग {pct_int} प्रतिशत हिस्सा प्रभावित है।" if pct_int > 0 else "इसका असर अभी मध्यम है।"
    elif severity == "High":
        en = f"This is a serious infection spreading fast, affecting about {pct_int} percent of this leaf." if pct_int > 0 else "This is a serious infection that spreads fast."
        hi = f"यह गंभीर रोग है और तेजी से फैलता है, अभी पत्ती का लगभग {pct_int} प्रतिशत हिस्सा प्रभावित है।" if pct_int > 0 else "यह गंभीर रोग है और तेजी से फैलता है।"
    elif severity == "Critical":
        en = f"This is very urgent, with about {pct_int} percent of the leaf damaged." if pct_int > 0 else "This is very urgent and needs action today."
        hi = f"यह अति गंभीर स्थिति है और पत्ती का लगभग {pct_int} प्रतिशत हिस्सा खराब दिख रहा है।" if pct_int > 0 else "यह अति गंभीर स्थिति है और आज ही उपाय करना जरूरी है।"
    else:
        en, hi = "", ""
    return {"en": en, "hi": hi}


def build_farmer_report(
    class_name: str,
    severity: str,
    confidence_pct: float,
    affected_area_pct: float,
) -> dict:
    """Build bilingual farmer-friendly report payloads for English and Hindi UI + speech."""
    guide = FARMER_DISEASE_GUIDES.get(class_name, FARMER_DISEASE_GUIDES["unknown"])
    intensity = INTENSITY_LABELS.get(severity, INTENSITY_LABELS["Unknown"])
    is_healthy = "healthy" in class_name.lower()
    damage = _describe_damage(affected_area_pct, is_healthy)
    spoken_tpl = SPOKEN_SUMMARIES.get(class_name, SPOKEN_SUMMARIES["unknown"])
    spoken_int = _spoken_intensity_phrase(severity, affected_area_pct)

    spoken_en = " ".join(spoken_tpl["en"].format(intensity_phrase=spoken_int["en"]).split())
    spoken_hi = " ".join(spoken_tpl["hi"].format(intensity_phrase=spoken_int["hi"]).split())

    high_confidence = confidence_pct >= 80.0
    match_status = {
        "is_strong": high_confidence,
        "en": "Very Sure Match" if high_confidence else "Needs Closer Check (Photo slightly unclear)",
        "hi": "सटीक पहचान" if high_confidence else "दोबारा जांच की सलाह (फोटो थोड़ी धुंधली है)",
    }

    return {
        "match_status": match_status,
        "intensity_meta": {
            "tier": intensity["tier"],
            "level": intensity["level"],
            "affected_area_pct": affected_area_pct,
        },
        "en": {
            **guide["en"],
            "intensity_badge": intensity["en"]["badge"],
            "intensity_headline": intensity["en"]["headline"],
            "intensity_note": intensity["en"]["note"],
            "damage_summary": damage["en"],
            "match_label": match_status["en"],
            "spoken_summary": spoken_en,
        },
        "hi": {
            **guide["hi"],
            "intensity_badge": intensity["hi"]["badge"],
            "intensity_headline": intensity["hi"]["headline"],
            "intensity_note": intensity["hi"]["note"],
            "damage_summary": damage["hi"],
            "match_label": match_status["hi"],
            "spoken_summary": spoken_hi,
        },
    }
