import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute, Router } from '@angular/router';
import { ApiService } from '../../core/api.service';
import { Question } from '../../core/models/candidate';

@Component({
  standalone: true,
  imports: [CommonModule],
  template: `
  <h2>Technical Assessment</h2>

  <ng-container *ngIf="questions?.length; else noQs">
    <form (ngSubmit)="submit()">
      <div *ngFor="let q of questions; let i=index" class="qblock">
        <p><strong>Q{{i+1}}.</strong> {{q.question}}</p>
        <div *ngFor="let opt of q.options; let j=index">
          <label>
            <input type="radio"
                   [name]="'q'+q.id"
                   [value]="optionLetter(j)"
                   (change)="answers[q.id] = optionLetter(j)"
            />
            {{ optionLetter(j) }}) {{opt}}
          </label>
        </div>
        <small>Skill: {{q.skill}} • Difficulty: {{q.difficulty}}</small>
      </div>

      <button type="submit" [disabled]="submitting">Submit Answers</button>
    </form>
    <p *ngIf="result">✅ Score: {{result.score | number:'1.0-0'}} — Status: {{result.status}}</p>
  </ng-container>

  <ng-template #noQs>
    <p>No questions yet. Ensure Round 1 passed or generate questions from server.</p>
  </ng-template>
  `
})
export class CandidateTestComponent implements OnInit {
  id = '';
  questions: Question[] = [];
  answers: Record<number, string> = {};
  submitting = false;
  result: { score: number; status: string } | null = null;

  constructor(private route: ActivatedRoute, private api: ApiService, private router: Router) {}

  ngOnInit() {
    this.id = this.route.snapshot.paramMap.get('id')!;
    this.api.getQuestions(this.id).subscribe(qs => this.questions = qs);
  }

  optionLetter(index: number) { return ['A','B','C','D'][index] || '?'; }

  submit() {
    this.submitting = true;
    this.api.submitAnswers(this.id, this.answers).subscribe(res => {
      this.result = res;
      this.submitting = false;
      // optional redirect when passed
      // if (res.status === 'round2_pass') this.router.navigate(['/candidates', this.id]);
    });
  }
}
