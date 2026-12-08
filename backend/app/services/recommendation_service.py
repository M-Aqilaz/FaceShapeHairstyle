from typing import Any, Dict, List, Optional

# Jenis rambut berdasarkan artikel:
# Widodo, Sibuea, Rivaldi (2023) - Sistem Pakar Pemilihan Model Gaya Rambut Pria (Forward Chaining)
HAIR_TYPES: Dict[str, Dict[str, str]] = {
    "lurus": {
        "code": "T001",
        "label": "Lurus",
        "description": "Helai rambut jatuh lurus alami tanpa gelombang.",
    },
    "bergelombang": {
        "code": "T002",
        "label": "Bergelombang",
        "description": "Memiliki pola gelombang lembut berbentuk huruf S.",
    },
    "ikal": {
        "code": "T003",
        "label": "Ikal",
        "description": "Gelombang lebih tegas dan bervolume alami.",
    },
    "keriting": {
        "code": "T004",
        "label": "Keriting",
        "description": "Pola ikal rapat atau spiral dengan tekstur penuh.",
    },
}

HAIR_TYPE_SYNONYMS: Dict[str, str] = {
    "lurus": "lurus",
    "straight": "lurus",
    "bergelombang": "bergelombang",
    "wavy": "bergelombang",
    "ikal": "ikal",
    "curly": "keriting",
    "keriting": "keriting",
    "kriting": "keriting",
}

GENDER_SYNONYMS: Dict[str, str] = {
    "male": "male",
    "pria": "male",
    "cowo": "male",
    "cowok": "male",
    "lakilaki": "male",
    "man": "male",
    "female": "female",
    "wanita": "female",
    "cewe": "female",
    "cewek": "female",
    "perempuan": "female",
    "woman": "female",
}

# Basis pengetahuan 15 model gaya rambut pria (M001-M015) dari artikel + koleksi gaya rambut wanita
HAIRSTYLE_CATALOG: List[Dict[str, Any]] = [
    {
        "code": "M001",
        "name": "Undercut",
        "face_shapes": ["oval", "round", "heart", "diamond", "oblong"],
        "hair_types": ["lurus", "bergelombang", "ikal", "keriting"],
        "description": "Bagian samping dan belakang dipotong tipis dengan bagian atas lebih panjang.",
        "reason": "Memberi kontras rapi antara sisi kepala dan bagian atas tanpa menambah lebar pipi.",
        "image_url": "/images/hairstyles/undercut.webp",
    },
    {
        "code": "M002",
        "name": "French Crop",
        "face_shapes": ["oval", "round", "heart", "square", "oblong"],
        "hair_types": ["lurus", "bergelombang", "keriting"],
        "description": "Poni pendek bertekstur dengan sisi kepala dipotong rapi.",
        "reason": "Membingkai dahi dengan rapi dan menjaga keseimbangan proporsi wajah.",
        "image_url": "/images/hairstyles/french_crop.webp",
    },
    {
        "code": "M003",
        "name": "Slick Back",
        "face_shapes": ["oval", "heart", "square"],
        "hair_types": ["lurus", "bergelombang", "ikal"],
        "description": "Rambut disisir ke belakang secara rapi dengan tampilan bersih.",
        "reason": "Menonjolkan struktur dahi dan garis rahang secara tegas dan profesional.",
        "image_url": "/images/hairstyles/slick_back.webp",
    },
    {
        "code": "M004",
        "name": "Pompadour",
        "face_shapes": ["oval", "square"],
        "hair_types": ["lurus", "bergelombang"],
        "description": "Volume tinggi di bagian depan yang disisir ke atas dan ke belakang.",
        "reason": "Menambah dimensi vertikal sehingga wajah terlihat lebih proporsional.",
        "image_url": "/images/hairstyles/pompadour.webp",
    },
    {
        "code": "M005",
        "name": "Crew Cut",
        "face_shapes": ["oval", "round", "heart", "square", "diamond", "oblong"],
        "hair_types": ["lurus", "bergelombang", "ikal", "keriting"],
        "description": "Potongan pendek rapi mengikuti kontur kepala dengan bagian atas sedikit lebih panjang.",
        "reason": "Praktis, bersih, dan cocok untuk hampir semua jenis rambut serta bentuk wajah.",
        "image_url": "/images/hairstyles/crew_cut.webp",
    },
    {
        "code": "M006",
        "name": "Comb Over",
        "face_shapes": ["oval", "round", "heart", "diamond"],
        "hair_types": ["lurus", "bergelombang", "ikal", "keriting"],
        "description": "Rambut disisir menyamping dengan transisi samping yang rapi.",
        "reason": "Memberi garis asimetris yang menyeimbangkan proporsi pipi dan dahi.",
        "image_url": "/images/hairstyles/comb_over.webp",
    },
    {
        "code": "M007",
        "name": "Side Part",
        "face_shapes": ["oval", "round", "square", "diamond", "oblong"],
        "hair_types": ["lurus", "bergelombang", "ikal", "keriting"],
        "description": "Belahan samping klasik dengan potongan rapi dan terstruktur.",
        "reason": "Menciptakan keseimbangan visual yang rapi dan mudah disesuaikan dengan tekstur rambut.",
        "image_url": "/images/hairstyles/side_part.webp",
    },
    {
        "code": "M008",
        "name": "Quiff",
        "face_shapes": ["oval", "round", "heart", "diamond"],
        "hair_types": ["lurus", "bergelombang", "ikal"],
        "description": "Bagian depan diangkat ke atas dengan tekstur alami yang bervolume.",
        "reason": "Memberi tinggi visual pada bagian atas kepala untuk menyeimbangkan wajah.",
        "image_url": "/images/hairstyles/quiff.webp",
    },
    {
        "code": "M009",
        "name": "Fade",
        "face_shapes": ["oval", "round"],
        "hair_types": ["lurus", "bergelombang", "ikal"],
        "description": "Gradasi potongan tipis dari bagian bawah menuju bagian atas yang lebih tebal.",
        "reason": "Merampingkan sisi kepala dan memberi kesan wajah lebih panjang.",
        "image_url": "/images/hairstyles/undercut.webp",
    },
    {
        "code": "M010",
        "name": "Short Sides",
        "face_shapes": ["oval", "round", "heart", "diamond"],
        "hair_types": ["lurus", "bergelombang", "ikal"],
        "description": "Sisi kanan-kiri dipotong pendek rapi sementara bagian atas dibiarkan natural.",
        "reason": "Menjaga lebar samping tetap terkontrol agar proporsi wajah terlihat seimbang.",
        "image_url": "/images/hairstyles/crew_cut.webp",
    },
    {
        "code": "M011",
        "name": "Buzz Cut",
        "face_shapes": ["oval", "round", "heart", "diamond", "square"],
        "hair_types": ["lurus", "bergelombang", "ikal"],
        "description": "Potongan sangat pendek dan seragam di seluruh kepala.",
        "reason": "Menonjolkan fitur wajah dan garis rahang secara bersih tanpa perlu penataan rumit.",
        "image_url": "/images/hairstyles/crew_cut.webp",
    },
    {
        "code": "M012",
        "name": "Caesar Cut",
        "face_shapes": ["oval", "round", "heart"],
        "hair_types": ["lurus", "bergelombang", "ikal"],
        "description": "Potongan pendek dengan poni rata pendek di bagian dahi.",
        "reason": "Membantu menyamarkan dahi lebar dan menjaga tampilan tetap ringkas.",
        "image_url": "/images/hairstyles/french_crop.webp",
    },
    {
        "code": "M013",
        "name": "Mohawk",
        "face_shapes": ["oval", "heart", "square"],
        "hair_types": ["lurus", "bergelombang", "ikal", "keriting"],
        "description": "Bagian tengah rambut dibiarkan lebih tebal dan tinggi dengan sisi tipis.",
        "reason": "Memberi aksen vertikal tegas yang menonjolkan karakter wajah.",
        "image_url": "/images/hairstyles/quiff.webp",
    },
    {
        "code": "M014",
        "name": "Textured Crop",
        "face_shapes": ["oval", "round", "heart", "diamond", "oblong"],
        "hair_types": ["lurus", "bergelombang", "ikal", "keriting"],
        "description": "Potongan pendek bertekstur layer dengan poni natural.",
        "reason": "Memanfaatkan tekstur alami rambut untuk menambah dimensi dan melembutkan sudut wajah.",
        "image_url": "/images/hairstyles/textured_crop.webp",
    },
    {
        "code": "M015",
        "name": "Spiky",
        "face_shapes": ["oval", "round", "square"],
        "hair_types": ["lurus", "bergelombang", "ikal"],
        "description": "Potongan pendek berujung runcing ke atas untuk tampilan dinamis.",
        "reason": "Menambah volume ke atas sehingga wajah terlihat lebih tegas dan proporsional.",
        "image_url": "/images/hairstyles/textured_crop.webp",
    },
    # Koleksi gaya rambut wanita
    {
        "name": "Wanita: Long Waves",
        "face_shapes": ["oval"],
        "hair_types": ["bergelombang", "ikal"],
        "description": "Gelombang panjang yang lembut dan membingkai wajah.",
        "reason": "Proporsi wajah oval yang seimbang cocok dengan beragam gaya rambut.",
        "image_url": "/images/hairstyles/long_waves.webp",
    },
    {
        "name": "Wanita: Sleek Bob",
        "face_shapes": ["oval"],
        "hair_types": ["lurus"],
        "description": "Bob rapi dengan panjang sekitar dagu.",
        "reason": "Menonjolkan proporsi wajah oval tanpa menutupi fitur wajah.",
        "image_url": "/images/hairstyles/sleek_bob.webp",
    },
    {
        "name": "Wanita: Layered Lob",
        "face_shapes": ["oval"],
        "hair_types": ["lurus", "bergelombang"],
        "description": "Potongan sebahu berlapis dengan tekstur ringan.",
        "reason": "Layer memberi gerak dengan tetap menjaga keseimbangan wajah.",
        "image_url": "/images/hairstyles/layered_lob.webp",
    },
    {
        "name": "Wanita: Long Layers with Side Bangs",
        "face_shapes": ["round"],
        "hair_types": ["lurus", "bergelombang"],
        "description": "Rambut panjang berlapis dengan poni menyamping.",
        "reason": "Layer panjang dan poni bersudut memberi kesan wajah lebih panjang.",
        "image_url": "/images/hairstyles/long_layers_side_bangs.webp",
    },
    {
        "name": "Wanita: Textured Lob",
        "face_shapes": ["round"],
        "hair_types": ["bergelombang", "ikal"],
        "description": "Lob bertekstur dengan panjang melewati dagu.",
        "reason": "Panjang dan tekstur membantu mengurangi kesan lebar pada pipi.",
        "image_url": "/images/hairstyles/textured_lob.webp",
    },
    {
        "name": "Wanita: Center Part with Long Layers",
        "face_shapes": ["round"],
        "hair_types": ["lurus", "bergelombang"],
        "description": "Belahan tengah dengan layer panjang.",
        "reason": "Garis belahan dan layer panjang menarik perhatian secara vertikal.",
        "image_url": "/images/hairstyles/center_part_long_layers.webp",
    },
    {
        "name": "Wanita: Piecey Shag with Curtain Bangs",
        "face_shapes": ["square"],
        "hair_types": ["bergelombang", "ikal", "keriting"],
        "description": "Shag bertekstur dengan poni tirai.",
        "reason": "Tekstur berlapis dan poni tirai membantu melembutkan sudut wajah.",
        "image_url": "/images/hairstyles/piecey_shag_curtain_bangs.webp",
    },
    {
        "name": "Wanita: Long Textured Layers",
        "face_shapes": ["square"],
        "hair_types": ["lurus", "bergelombang", "ikal"],
        "description": "Layer panjang dengan tekstur dan gerak.",
        "reason": "Layer bertekstur melembutkan garis rahang yang tegas.",
        "image_url": "/images/hairstyles/long_textured_layers.webp",
    },
    {
        "name": "Wanita: Side-Swept Waves",
        "face_shapes": ["square"],
        "hair_types": ["bergelombang", "ikal"],
        "description": "Gelombang lembut dengan belahan menyamping.",
        "reason": "Arah samping dan gelombang memberi garis yang lebih lembut pada wajah.",
        "image_url": "/images/hairstyles/side_swept_waves.webp",
    },
    {
        "name": "Wanita: Chin-Length Bob with Side Bangs",
        "face_shapes": ["heart"],
        "hair_types": ["lurus", "bergelombang"],
        "description": "Bob sepanjang dagu dengan poni menyamping.",
        "reason": "Panjang bob dan poni samping membantu menyeimbangkan dahi dan dagu.",
        "image_url": "/images/hairstyles/chin_length_bob_side_bangs.webp",
    },
    {
        "name": "Wanita: Layered Lob with Waves",
        "face_shapes": ["heart"],
        "hair_types": ["bergelombang", "ikal"],
        "description": "Lob berlapis dengan gelombang lembut.",
        "reason": "Layer dan gelombang menambah gerak serta keseimbangan di sekitar rahang.",
        "image_url": "/images/hairstyles/layered_lob_waves.webp",
    },
    {
        "name": "Wanita: Soft Side-Parted Pixie",
        "face_shapes": ["heart"],
        "hair_types": ["lurus", "bergelombang"],
        "description": "Pixie bertekstur lembut dengan belahan samping.",
        "reason": "Belahan samping membantu mengimbangi dahi yang lebih lebar.",
        "image_url": "/images/hairstyles/soft_side_parted_pixie.webp",
    },
    {
        "name": "Wanita: Shoulder-Length Shag",
        "face_shapes": ["oblong"],
        "hair_types": ["bergelombang", "ikal", "keriting"],
        "description": "Shag sebahu dengan layer dan volume samping.",
        "reason": "Panjang sebahu dan volume samping membantu menyeimbangkan wajah memanjang.",
        "image_url": "/images/hairstyles/shoulder_length_shag.webp",
    },
    {
        "name": "Wanita: Side-Swept Bangs with Layers",
        "face_shapes": ["oblong"],
        "hair_types": ["lurus", "bergelombang"],
        "description": "Poni menyamping dipadukan dengan layer.",
        "reason": "Poni dan layer memberi kesan lebih lebar pada sisi wajah.",
        "image_url": "/images/hairstyles/side_swept_bangs_layers.webp",
    },
    {
        "name": "Wanita: Wavy Lob",
        "face_shapes": ["oblong"],
        "hair_types": ["bergelombang", "ikal"],
        "description": "Lob bergelombang dengan ujung bertekstur.",
        "reason": "Gelombang di sekitar sisi wajah menambah kesan lebar dan lembut.",
        "image_url": "/images/hairstyles/wavy_lob.webp",
    },
    {
        "name": "Wanita: Wavy Side Part",
        "face_shapes": ["diamond"],
        "hair_types": ["bergelombang", "ikal"],
        "description": "Rambut sebahu bergelombang dengan belahan samping.",
        "reason": "Panjang sebahu dan belahan samping menonjolkan tulang pipi tanpa menambah panjang visual.",
        "image_url": "/images/hairstyles/wavy_side_part.webp",
    },
    {
        "name": "Wanita: Side-Parted Lob",
        "face_shapes": ["diamond"],
        "hair_types": ["lurus", "bergelombang"],
        "description": "Lob bertekstur dengan belahan samping.",
        "reason": "Panjang lebih pendek dan gelombang lembut menjaga keseimbangan wajah diamond.",
        "image_url": "/images/hairstyles/side_parted_lob.webp",
    },
    {
        "name": "Wanita: Soft Shoulder-Length Layers",
        "face_shapes": ["diamond"],
        "hair_types": ["lurus", "bergelombang", "ikal"],
        "description": "Layer lembut sebahu dengan gelombang ringan.",
        "reason": "Tekstur lembut membingkai tulang pipi dan mempertahankan proporsi.",
        "image_url": "/images/hairstyles/soft_shoulder_length_layers.webp",
    },
]

RECOMMENDATIONS_DATA: Dict[str, Dict[str, Any]] = {
    "oval": {
        "label": "Oval",
        "blurb": "Proporsi paling seimbang",
        "description": (
            "Bentuk wajah oval memiliki proporsi panjang wajah yang lebih besar "
            "dibandingkan lebarnya dengan garis rahang yang relatif halus. Hampir "
            "semua gaya rambut cocok, cukup jaga volume agar proporsi tidak berubah."
        ),
        "traits": [
            "Panjang wajah > lebar",
            "Rahang membulat halus",
            "Dahi sedikit lebih lebar dari dagu",
        ],
    },
    "round": {
        "label": "Round",
        "blurb": "Sudut wajah lembut",
        "description": (
            "Bentuk wajah round memiliki panjang dan lebar yang hampir sama dengan "
            "pipi penuh dan garis rahang membulat. Gaya rambut bertekstur dengan volume "
            "di atas membantu memanjangkan tampilan wajah."
        ),
        "traits": [
            "Panjang ≈ lebar",
            "Pipi penuh",
            "Rahang dan dagu membulat",
        ],
    },
    "square": {
        "label": "Square",
        "blurb": "Rahang tegas dan kuat",
        "description": (
            "Bentuk wajah square memiliki dahi, tulang pipi, dan rahang yang lebarnya "
            "hampir sama dengan garis rahang tegas. Gaya dengan sedikit volume di atas "
            "dan sisi rapi menonjolkan struktur wajah yang kuat."
        ),
        "traits": [
            "Dahi, pipi, rahang hampir selebar",
            "Garis rahang tajam",
            "Struktur wajah kuat",
        ],
    },
    "heart": {
        "label": "Heart",
        "blurb": "Dahi lebar, dagu runcing",
        "description": (
            "Bentuk wajah heart memiliki dahi dan tulang pipi lebih lebar dengan dagu "
            "yang lebih runcing. Gaya rambut yang menambah volume di bagian bawah atau "
            "samping membantu menyeimbangkan dahi."
        ),
        "traits": [
            "Dahi lebar",
            "Tulang pipi menonjol",
            "Dagu runcing",
        ],
    },
    "oblong": {
        "label": "Oblong / Long",
        "blurb": "Wajah memanjang",
        "description": (
            "Bentuk wajah oblong memiliki panjang wajah yang jelas lebih besar dari "
            "lebarnya dengan dahi, pipi, dan rahang hampir sejajar. Gaya rambut yang "
            "menambah lebar di samping dan menghindari volume tinggi membantu menyeimbangkan proporsi."
        ),
        "traits": [
            "Panjang wajah > lebar secara signifikan",
            "Dahi, pipi, rahang sejajar",
            "Dagu memanjang",
        ],
    },
    "diamond": {
        "label": "Diamond",
        "blurb": "Tulang pipi tegas & bersudut",
        "description": (
            "Bentuk wajah diamond memiliki tulang pipi lebar dan menonjol, dengan dahi sempit "
            "dan dagu runcing bersudut. Gaya rambut bertekstur, poni, atau belahan samping "
            "menambah kepenuhan pada dahi dan melembutkan sudut rahang."
        ),
        "traits": [
            "Tulang pipi terlebar dibanding dahi dan rahang",
            "Dahi dan dagu meruncing sempit",
            "Garis rahang bersudut tegas",
        ],
    },
}

# Synonyms for normalization
SHAPE_SYNONYMS = {
    "oval": "oval",
    "round": "round",
    "bulat": "round",
    "square": "square",
    "kotak": "square",
    "persegi": "square",
    "heart": "heart",
    "hati": "heart",
    "triangle": "heart",
    "oblong": "oblong",
    "long": "oblong",
    "panjang": "oblong",
    "rectangle": "oblong",
    "diamond": "diamond",
    "wajik": "diamond",
}


def normalize_face_shape(shape_input: str) -> str:
    key = str(shape_input).strip().lower().replace("-", "").replace("_", "")
    for syn, canonical in SHAPE_SYNONYMS.items():
        if key == syn or key.startswith(syn):
            return canonical
    return "oval"


def normalize_hair_type(hair_input: Optional[str]) -> Optional[str]:
    if not hair_input:
        return None
    key = str(hair_input).strip().lower().replace("-", "").replace("_", "")
    return HAIR_TYPE_SYNONYMS.get(key)


def normalize_gender(gender_input: Optional[str]) -> str:
    if not gender_input:
        return "male"
    key = str(gender_input).strip().lower().replace("-", "").replace("_", "").replace(" ", "")
    return GENDER_SYNONYMS.get(key, "male")


def get_recommendations_for_shape(
    shape_input: str,
    hair_type_input: Optional[str] = None,
    gender_input: Optional[str] = "male",
) -> List[Dict[str, Any]]:
    canonical_shape = normalize_face_shape(shape_input)
    canonical_hair = normalize_hair_type(hair_type_input)
    canonical_gender = normalize_gender(gender_input)

    results: List[Dict[str, Any]] = []
    for item in HAIRSTYLE_CATALOG:
        item_gender = item.get("gender") or ("female" if item["name"].startswith("Wanita:") else "male")
        if item_gender != canonical_gender:
            continue
        if canonical_shape not in item["face_shapes"]:
            continue
        if canonical_hair and canonical_hair not in item["hair_types"]:
            continue
        rec: Dict[str, Any] = {
            "name": item["name"],
            "gender": item_gender,
            "description": item["description"],
            "reason": item["reason"],
            "image_url": item["image_url"],
            "hair_types": item["hair_types"],
        }
        if "code" in item:
            rec["code"] = item["code"]
        results.append(rec)
    return results


def get_shape_info(
    shape_input: str,
    hair_type_input: Optional[str] = None,
    gender_input: Optional[str] = "male",
) -> Optional[Dict[str, Any]]:
    canonical = normalize_face_shape(shape_input)
    base = RECOMMENDATIONS_DATA.get(canonical)
    if not base:
        return None
    return {
        **base,
        "recommendations": get_recommendations_for_shape(canonical, hair_type_input, gender_input),
    }
