import { inject, Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../environments/environment';
import { Observable } from 'rxjs';
import { Candidate, Question } from './models/candidate';

@Injectable({ providedIn: 'root' })
export class ApiService {
  public base = environment.apiBaseUrl;

  constructor(public http: HttpClient = inject(HttpClient)) {}

  // CANDIDATES
  listCandidates(): Observable<Candidate[]> {
    return this.http.get<Candidate[]>(`${this.base}/candidates`);
  }

  getCandidate(id: string): Observable<Candidate> {
    return this.http.get<Candidate>(`${this.base}/candidates/${id}`);
  }

  registerCandidate(form: { name: string; email: string; resume: File; }): Observable<{ candidateId: string }> {
    const fd = new FormData();
    fd.append('name', form.name);
    fd.append('email', form.email);
    fd.append('resume', form.resume);
    return this.http.post<{ candidateId: string }>(`${this.base}/candidates`, fd);
    // FastAPI endpoint expects UploadFile=Form(...), Form fields
  }

  // RUN FULL PROCESS (server-side all rounds)
  runProcess(id: string): Observable<{ started: boolean }> {
    return this.http.post<{ started: boolean }>(`${this.base}/candidates/${id}/run`, {});
  }

  // ROUND 2
  getQuestions(id: string): Observable<Question[]> {
    return this.http.get<Question[]>(`${this.base}/candidates/${id}/questions`);
  }

  submitAnswers(id: string, answers: Record<number, string>): Observable<{ score: number; status: string; }> {
    return this.http.post<{ score: number; status: string; }>(`${this.base}/candidates/${id}/answers`, { answers });
  }

  // ROUND 3 (optional trigger if you expose it separately)
  runHr(id: string): Observable<{ score: number; status: string; }> {
    return this.http.post<{ score: number; status: string; }>(`${this.base}/candidates/${id}/hr`, {});
  }
}
