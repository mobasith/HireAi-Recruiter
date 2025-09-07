import { Component, OnDestroy, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute } from '@angular/router';
import { ApiService } from '../../core/api.service';
import { Candidate } from '../../core/models/candidate';
import { interval, Subscription, switchMap } from 'rxjs';

@Component({
  standalone: true,
  imports: [CommonModule],
  template: `
  <h2>{{c?.name}}</h2>
  <p>Email: {{c?.email}}</p>
  <p>Status: <strong>{{c?.status}}</strong></p>

  <section class="scores" *ngIf="c">
    <div>Round 1: {{c.round1_score ?? '-'}}</div>
    <div>Round 2: {{c.round2_score ?? '-'}}</div>
    <div>Round 3: {{c.round3_score ?? '-'}}</div>
  </section>

  <section *ngIf="c?.technical_skills?.length">
    <h3>Technical Skills</h3>
    <ul class="inline"><li *ngFor="let s of c.technical_skills">{{s}}</li></ul>
  </section>

  <section *ngIf="c?.achievements?.length">
    <h3>Achievements</h3>
    <ul><li *ngFor="let a of c.achievements">{{a}}</li></ul>
  </section>

  <div class="actions">
    <button (click)="run()" [disabled]="running">Run Recruitment Process</button>
  </div>
  <p *ngIf="running">Running… polling for updates…</p>
  `
})
export class CandidateDetailComponent implements OnInit, OnDestroy {
  id = '';
  c: Candidate | null = null;
  running = false;
  pollSub?: Subscription;

  constructor(private route: ActivatedRoute, private api: ApiService) {}

  ngOnInit() {
    this.id = this.route.snapshot.paramMap.get('id')!;
    this.load();
  }

  load() {
    this.api.getCandidate(this.id).subscribe(c => this.c = c);
  }

  run() {
    this.running = true;
    this.api.runProcess(this.id).subscribe(() => {
      this.pollSub = interval(3000).pipe(
        switchMap(() => this.api.getCandidate(this.id))
      ).subscribe(c => {
        this.c = c;
        if (['hired','round1_fail','round2_fail','round3_fail'].includes(c.status)) {
          this.running = false;
          this.pollSub?.unsubscribe();
        }
      });
    });
  }

  ngOnDestroy() { this.pollSub?.unsubscribe(); }
}
