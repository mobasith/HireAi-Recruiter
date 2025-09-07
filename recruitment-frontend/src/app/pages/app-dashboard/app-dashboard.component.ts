import { Component, OnInit, computed, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ApiService } from '../../core/api.service';
import { Candidate } from '../../core/models/candidate';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule],
  template: `
  <section>
    <h2>App Dashboard</h2>
    <div class="kpis">
      <div class="card">Total: {{ candidates().length }}</div>
      <div class="card">Hired: {{ hiredCount() }}</div>
      <div class="card">In Progress: {{ inProgressCount() }}</div>
    </div>
  </section>
  `
})
export class AppDashboardComponent implements OnInit {
  candidates = signal<Candidate[]>([]);

  hiredCount = computed(() => this.candidates().filter(c => c.status === 'hired').length);
  inProgressCount = computed(() =>
    this.candidates().filter(c => !['hired','round1_fail','round2_fail','round3_fail'].includes(c.status)).length
  );

  constructor(private api: ApiService) {}
  ngOnInit() { this.api.listCandidates().subscribe(cs => this.candidates.set(cs)); }
}
