export type CandidateStatus =
  | 'registered' | 'round1_pass' | 'round1_fail'
  | 'round2_pass' | 'round2_fail'
  | 'round3_fail' | 'hired';

export interface Candidate {
  id: string;
  name: string;
  email: string;
  resumePath?: string;
  resumeContent?: string;
  technical_skills?: string[];
  achievements?: string[];
  round1_score?: number;
  round2_score?: number;
  round3_score?: number;
  status: CandidateStatus;
  createdAt?: string;
  updatedAt?: string;
}

export interface Question {
  id: number;
  skill: string;
  question: string;
  options: string[];
  correct_answer: string; // only server knows
  difficulty: 'Easy' | 'Medium' | 'Hard' | string;
}
