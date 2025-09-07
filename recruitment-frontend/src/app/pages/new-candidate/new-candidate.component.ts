import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { ApiService } from '../../core/api.service';
import { Router } from '@angular/router';

@Component({
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule],
  template: `
  <h2>New Candidate</h2>
  <form [formGroup]="form" (ngSubmit)="submit()">
    <label>Name <input formControlName="name" /></label>
    <label>Email <input formControlName="email" type="email"/></label>
    <label>Resume (PDF) <input type="file" (change)="pickFile($event)" accept="application/pdf"/></label>

    <button type="submit" [disabled]="form.invalid || !resume">Register</button>
  </form>
  <p *ngIf="error" style="color:#b00">{{error}}</p>
  `
})
export class NewCandidateComponent {
  form = this.fb.group({
    name: ['', Validators.required],
    email: ['', [Validators.required, Validators.email]],
  });
  resume: File | null = null;
  error = '';

  constructor(private fb: FormBuilder, private api: ApiService, private router: Router) {}

  pickFile(ev: Event) {
    const input = ev.target as HTMLInputElement;
    this.resume = (input.files && input.files[0]) ? input.files[0] : null;
  }

  submit() {
    if (!this.resume) { this.error = 'Please attach a PDF resume.'; return; }
    const { name, email } = this.form.value;
    this.api.registerCandidate({ name: name!, email: email!, resume: this.resume })
      .subscribe({
        next: (res) => this.router.navigate(['/candidates', res.candidateId]),
        error: (e) => this.error = e?.error?.detail || e?.error?.message || 'Registration failed'
      });
  }
}
