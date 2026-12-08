export type FaceShape = "oval" | "round" | "square" | "heart" | "oblong" | "diamond";
export type HairType = "lurus" | "bergelombang" | "ikal" | "keriting";
export type Gender = "male" | "female";

export interface Recommendation {
  code?: string;
  gender?: Gender;
  name: string;
  description?: string;
  reason?: string;
  image_url?: string;
  hair_types?: HairType[];
}

export interface PredictionResult {
  face_shape: FaceShape;
  confidence: number; // 0..1
  description: string;
  recommendations: Recommendation[];
  recommendationsFromBackend: boolean;
  raw: unknown;
}

export interface FaceShapeInfo {
  label: string;
  blurb: string;
  description: string;
  traits: string[];
  fallback: Recommendation[];
}
