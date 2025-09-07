import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink } from '@angular/router';
import { ApiService } from '../../core/api.service';
import { Candidate } from '../../core/models/candidate';

@Component({
  standalone: true,
  imports: [CommonModule, RouterLink],
  template: `
  <h2>Candidates</h2>
  <table class="table">
    <thead>
      <tr>
        <th>Name</th><th>Email</th><th>Status</th><th>R1</th><th>R2</th><th>R3</th><th></th>
      </tr>
    </thead>
    <tbody>
      <tr *ngFor="let c of candidates">
        <td>{{c.name}}</td>
        <td>{{c.email}}</td>
        <td><span class="badge">{{c.status}}</span></td>
        <td>{{c.round1_score ?? '-'}}</td>
        <td>{{c.round2_score ?? '-'}}</td>
        <td>{{c.round3_score ?? '-'}}</td>
        <td class="actions">
          <a [routerLink]="['/candidates', c.id]">Open</a>
          <a [routerLink]="['/candidates', c.id, 'test']">Test</a>
        </td>
      </tr>
    </tbody>
  </table>
  `
})
export class CandidatesListComponent implements OnInit {
  candidates: Candidate[] = [];
  constructor(private api: ApiService) {}
  ngOnInit() { this.api.listCandidates().subscribe(cs => this.candidates = cs); }
}
