import { Component } from '@angular/core';
import { RouterLink, RouterOutlet } from '@angular/router';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [RouterOutlet, RouterLink],
  template: `
  <header class="shell">
    <h1>Recruitment System</h1>
    <nav>
      <a routerLink="/">Dashboard</a>
      <a routerLink="/candidates">Candidates</a>
      <a routerLink="/candidates/new">New Candidate</a>
    </nav>
  </header>
  <main class="container">
    <router-outlet />
  </main>
  `
})
export class AppComponent {}
