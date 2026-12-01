import type { FaceShape, FaceShapeInfo, HairType, Recommendation } from "./types";

export const HAIR_TYPES: Record<HairType, { code: string; label: string; description: string }> = {
  lurus: { code: "T001", label: "Lurus", description: "Helai rambut jatuh lurus alami tanpa gelombang." },
  bergelombang: { code: "T002", label: "Bergelombang", description: "Memiliki pola gelombang lembut berbentuk huruf S." },
  ikal: { code: "T003", label: "Ikal", description: "Gelombang lebih tegas dan bervolume alami." },
  keriting: { code: "T004", label: "Keriting", description: "Pola ikal rapat atau spiral dengan tekstur penuh." },
};

export const HAIR_TYPE_KEYS = Object.keys(HAIR_TYPES) as HairType[];

export const APP = {
  name: "Hairmory",
  tagline: "Kenali bentuk wajahmu, temukan gaya rambut yang pas.",
  intro:
    "Hairmory menganalisis foto wajah Anda menggunakan ekstraksi fitur HOG dan model klasifikasi machine learning, lalu merekomendasikan gaya rambut yang paling cocok untuk bentuk wajah tersebut.",
};

export const TIPS = [
  "Gunakan foto wajah tampak depan, menghadap kamera sejajar mata.",
  "Pastikan cahaya datang dari DEPAN wajah (hindari membelakangi jendela/lampu).",
  "Jaga jarak ~60–80 cm dari kamera agar proporsi wajah tidak mengalami distorsi cembung.",
  "Pastikan dahi, tulang pipi, dan garis rahang terlihat jelas.",
];

export const MAX_BYTES = 8 * 1024 * 1024;
export const ACCEPTED = ["image/jpeg", "image/png", "image/jpg"];

export const FACE_SHAPES: Record<FaceShape, FaceShapeInfo> = {
  oval: {
    label: "Oval",
    blurb: "Proporsi paling seimbang",
    description:
      "Bentuk wajah oval memiliki proporsi panjang wajah yang lebih besar dibandingkan lebarnya dengan garis rahang yang relatif halus. Hampir semua gaya rambut cocok, cukup jaga volume agar proporsi tidak berubah.",
    traits: ["Panjang wajah > lebar", "Rahang membulat halus", "Dahi sedikit lebih lebar dari dagu"],
    fallback: [
      { name: "Side Part", description: "Belahan samping dengan volume terkontrol.", reason: "Menjaga proporsi alami wajah oval tanpa menambah lebar." },
      { name: "Pompadour", description: "Volume tinggi di bagian depan.", reason: "Memberi kesan tegas tanpa mengganggu keseimbangan oval." },
      { name: "Quiff", description: "Bagian depan diangkat sedikit acak.", reason: "Menambah dimensi pada wajah yang proporsional." },
    ],
  },
  round: {
    label: "Round",
    blurb: "Sudut wajah lembut",
    description:
      "Bentuk wajah round memiliki panjang dan lebar yang hampir sama dengan pipi penuh dan garis rahang membulat. Gaya rambut bertekstur dengan volume di atas membantu memanjangkan tampilan wajah.",
    traits: ["Panjang ≈ lebar", "Pipi penuh", "Rahang dan dagu membulat"],
    fallback: [
      { name: "Pompadour", description: "Volume tinggi di atas dahi.", reason: "Menambah tinggi visual sehingga wajah terlihat lebih panjang." },
      { name: "High Fade + Textured Top", description: "Sisi tipis, atas bertekstur.", reason: "Mengurangi lebar sisi wajah dan memusatkan perhatian ke atas." },
      { name: "Side Part Quiff", description: "Belahan samping dengan sedikit angkatan.", reason: "Memberi sudut tegas pada wajah yang lembut." },
    ],
  },
  square: {
    label: "Square",
    blurb: "Rahang tegas dan kuat",
    description:
      "Bentuk wajah square memiliki dahi, tulang pipi, dan rahang yang lebarnya hampir sama dengan garis rahang tegas. Gaya dengan sedikit volume di atas dan sisi rapi menonjolkan struktur wajah yang kuat.",
    traits: ["Dahi, pipi, rahang hampir selebar", "Garis rahang tajam", "Struktur wajah kuat"],
    fallback: [
      { name: "Crew Cut", description: "Potongan pendek rapi mengikuti bentuk kepala.", reason: "Menonjolkan rahang tegas tanpa menambah lebar." },
      { name: "Buzz Cut", description: "Sangat pendek dan seragam.", reason: "Menegaskan kesan maskulin dan bersih." },
      { name: "Short Quiff", description: "Angkatan pendek di depan.", reason: "Menambah dimensi vertikal yang menyeimbangkan rahang." },
    ],
  },
  heart: {
    label: "Heart",
    blurb: "Dahi lebar, dagu runcing",
    description:
      "Bentuk wajah heart memiliki dahi dan tulang pipi lebih lebar dengan dagu yang lebih runcing. Gaya rambut yang menambah volume di bagian bawah atau samping membantu menyeimbangkan dahi.",
    traits: ["Dahi lebar", "Tulang pipi menonjol", "Dagu runcing"],
    fallback: [
      { name: "Medium Textured Fringe", description: "Poni bertekstur menutup sebagian dahi.", reason: "Mengurangi kesan lebar pada dahi." },
      { name: "Side-Swept", description: "Rambut disisir ke satu sisi.", reason: "Memecah simetri dahi dan menambah volume samping." },
      { name: "Curtain Hair", description: "Belah tengah bergelombang.", reason: "Menutup sudut dahi dan menyeimbangkan dagu runcing." },
    ],
  },
  oblong: {
    label: "Oblong / Long",
    blurb: "Wajah memanjang",
    description:
      "Bentuk wajah oblong memiliki panjang wajah yang jelas lebih besar dari lebarnya dengan dahi, pipi, dan rahang hampir sejajar. Gaya rambut yang menambah lebar di samping dan menghindari volume tinggi membantu menyeimbangkan proporsi.",
    traits: ["Panjang wajah > lebar secara signifikan", "Dahi, pipi, rahang sejajar", "Dagu memanjang"],
    fallback: [
      { name: "Classic Side Part", description: "Belahan samping dengan sisi sedikit lebih panjang.", reason: "Menambah lebar visual pada wajah memanjang." },
      { name: "French Crop", description: "Poni pendek dengan sisi rapi.", reason: "Memendekkan tampilan dahi tanpa volume berlebih." },
      { name: "Fringe", description: "Poni jatuh menutup dahi.", reason: "Memotong panjang visual wajah." },
    ],
  },
  diamond: {
    label: "Diamond",
    blurb: "Tulang pipi tegas & bersudut",
    description:
      "Bentuk wajah diamond memiliki tulang pipi lebar dan menonjol, dengan dahi sempit dan dagu runcing bersudut. Gaya rambut bertekstur, poni, atau belahan samping menambah kepenuhan pada dahi dan melembutkan sudut rahang.",
    traits: ["Tulang pipi terlebar", "Dahi dan dagu meruncing sempit", "Garis rahang bersudut tegas"],
    fallback: [
      { name: "Textured Crop", description: "Poni bertekstur dengan sisi proporsional.", reason: "Melembutkan sudut tajam tulang pipi dan memberi dimensi pada dahi." },
      { name: "Side Fringe", description: "Poni samping yang jatuh alami di atas dahi.", reason: "Menyeimbangkan lebar tulang pipi dan menyamarkan dahi sempit." },
      { name: "Messy Quiff", description: "Volume medium di bagian atas.", reason: "Memberikan proporsi seimbang antara dahi dan dagu lancip." },
    ],
  },
};

export const SHAPE_KEYS = Object.keys(FACE_SHAPES) as FaceShape[];

export interface HairstyleRule extends Recommendation {
  code: string;
  face_shapes: FaceShape[];
  hair_types: HairType[];
}

/** 15 Model Gaya Rambut berdasarkan artikel Widodo dkk. (2023) - Metode Forward Chaining. */
export const HAIRSTYLE_RULES: HairstyleRule[] = [
  {
    code: "M001",
    name: "Undercut",
    face_shapes: ["oval", "round", "heart", "diamond", "oblong"],
    hair_types: ["lurus", "bergelombang", "ikal", "keriting"],
    description: "Bagian samping dan belakang dipotong tipis dengan bagian atas lebih panjang.",
    reason: "Memberi kontras rapi antara sisi kepala dan bagian atas tanpa menambah lebar pipi.",
    image_url: "/images/hairstyles/undercut.webp",
  },
  {
    code: "M002",
    name: "French Crop",
    face_shapes: ["oval", "round", "heart", "square", "oblong"],
    hair_types: ["lurus", "bergelombang", "keriting"],
    description: "Poni pendek bertekstur dengan sisi kepala dipotong rapi.",
    reason: "Membingkai dahi dengan rapi dan menjaga keseimbangan proporsi wajah.",
    image_url: "/images/hairstyles/french_crop.webp",
  },
  {
    code: "M003",
    name: "Slick Back",
    face_shapes: ["oval", "heart", "square"],
    hair_types: ["lurus", "bergelombang", "ikal"],
    description: "Rambut disisir ke belakang secara rapi dengan tampilan bersih.",
    reason: "Menonjolkan struktur dahi dan garis rahang secara tegas dan profesional.",
    image_url: "/images/hairstyles/slick_back.webp",
  },
  {
    code: "M004",
    name: "Pompadour",
    face_shapes: ["oval", "square"],
    hair_types: ["lurus", "bergelombang"],
    description: "Volume tinggi di bagian depan yang disisir ke atas dan ke belakang.",
    reason: "Menambah dimensi vertikal sehingga wajah terlihat lebih proporsional.",
    image_url: "/images/hairstyles/pompadour.webp",
  },
  {
    code: "M005",
    name: "Crew Cut",
    face_shapes: ["oval", "round", "heart", "square", "diamond", "oblong"],
    hair_types: ["lurus", "bergelombang", "ikal", "keriting"],
    description: "Potongan pendek rapi mengikuti kontur kepala dengan bagian atas sedikit lebih panjang.",
    reason: "Praktis, bersih, dan cocok untuk hampir semua jenis rambut serta bentuk wajah.",
    image_url: "/images/hairstyles/crew_cut.webp",
  },
  {
    code: "M006",
    name: "Comb Over",
    face_shapes: ["oval", "round", "heart", "diamond"],
    hair_types: ["lurus", "bergelombang", "ikal", "keriting"],
    description: "Rambut disisir menyamping dengan transisi samping yang rapi.",
    reason: "Memberi garis asimetris yang menyeimbangkan proporsi pipi dan dahi.",
    image_url: "/images/hairstyles/comb_over.webp",
  },
  {
    code: "M007",
    name: "Side Part",
    face_shapes: ["oval", "round", "square", "diamond", "oblong"],
    hair_types: ["lurus", "bergelombang", "ikal", "keriting"],
    description: "Belahan samping klasik dengan potongan rapi dan terstruktur.",
    reason: "Menciptakan keseimbangan visual yang rapi dan mudah disesuaikan dengan tekstur rambut.",
    image_url: "/images/hairstyles/side_part.webp",
  },
  {
    code: "M008",
    name: "Quiff",
    face_shapes: ["oval", "round", "heart", "diamond"],
    hair_types: ["lurus", "bergelombang", "ikal"],
    description: "Bagian depan diangkat ke atas dengan tekstur alami yang bervolume.",
    reason: "Memberi tinggi visual pada bagian atas kepala untuk menyeimbangkan wajah.",
    image_url: "/images/hairstyles/quiff.webp",
  },
  {
    code: "M009",
    name: "Fade",
    face_shapes: ["oval", "round"],
    hair_types: ["lurus", "bergelombang", "ikal"],
    description: "Gradasi potongan tipis dari bagian bawah menuju bagian atas yang lebih tebal.",
    reason: "Merampingkan sisi kepala dan memberi kesan wajah lebih panjang.",
  },
  {
    code: "M010",
    name: "Short Sides",
    face_shapes: ["oval", "round", "heart", "diamond"],
    hair_types: ["lurus", "bergelombang", "ikal"],
    description: "Sisi kanan-kiri dipotong pendek rapi sementara bagian atas dibiarkan natural.",
    reason: "Menjaga lebar samping tetap terkontrol agar proporsi wajah terlihat seimbang.",
  },
  {
    code: "M011",
    name: "Buzz Cut",
    face_shapes: ["oval", "round", "heart", "diamond", "square"],
    hair_types: ["lurus", "bergelombang", "ikal"],
    description: "Potongan sangat pendek dan seragam di seluruh kepala.",
    reason: "Menonjolkan fitur wajah dan garis rahang secara bersih tanpa perlu penataan rumit.",
  },
  {
    code: "M012",
    name: "Caesar Cut",
    face_shapes: ["oval", "round", "heart"],
    hair_types: ["lurus", "bergelombang", "ikal"],
    description: "Potongan pendek dengan poni rata pendek di bagian dahi.",
    reason: "Membantu menyamarkan dahi lebar dan menjaga tampilan tetap ringkas.",
  },
  {
    code: "M013",
    name: "Mohawk",
    face_shapes: ["oval", "heart", "square"],
    hair_types: ["lurus", "bergelombang", "ikal", "keriting"],
    description: "Bagian tengah rambut dibiarkan lebih tebal dan tinggi dengan sisi tipis.",
    reason: "Memberi aksen vertikal tegas yang menonjolkan karakter wajah.",
  },
  {
    code: "M014",
    name: "Textured Crop",
    face_shapes: ["oval", "round", "heart", "diamond", "oblong"],
    hair_types: ["lurus", "bergelombang", "ikal", "keriting"],
    description: "Potongan pendek bertekstur layer dengan poni natural.",
    reason: "Memanfaatkan tekstur alami rambut untuk menambah dimensi dan melembutkan sudut wajah.",
    image_url: "/images/hairstyles/textured_crop.webp",
  },
  {
    code: "M015",
    name: "Spiky",
    face_shapes: ["oval", "round", "square"],
    hair_types: ["lurus", "bergelombang", "ikal"],
    description: "Potongan pendek berujung runcing ke atas untuk tampilan dinamis.",
    reason: "Menambah volume ke atas sehingga wajah terlihat lebih tegas dan proporsional.",
  },
];

/** Rekomendasi berdasarkan bentuk wajah & jenis rambut (aturan Forward Chaining artikel). */
export function filterRecommendationsByHairType(
  shape: FaceShape,
  hairType: HairType | "all",
  baseRecs?: Recommendation[],
): Recommendation[] {
  const source: Recommendation[] =
    baseRecs && baseRecs.length > 0 && baseRecs.some((r) => r.hair_types?.length)
      ? baseRecs
      : HAIRSTYLE_RULES.filter((r) => r.face_shapes.includes(shape));

  if (hairType === "all") return source;
  return source.filter((r) => !r.hair_types || r.hair_types.includes(hairType));
}

/** Rekomendasi cadangan bila endpoint backend tidak tersedia. */
export function fallbackRecommendations(shape: FaceShape): Recommendation[] {
  const matched = HAIRSTYLE_RULES.filter((r) => r.face_shapes.includes(shape));
  return matched.length ? matched : (FACE_SHAPES[shape]?.fallback ?? []);
}
