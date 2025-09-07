import { Routes } from '@angular/router';
import { AppDashboardComponent } from './pages/app-dashboard/app-dashboard.component';
import { CandidatesListComponent } from './pages/candidates-list/candidates-list.component';
import { NewCandidateComponent } from './pages/new-candidate/new-candidate.component';
import { CandidateDetailComponent } from './pages/candidate-detail/candidate-detail.component';
import { CandidateTestComponent } from './pages/candidate-test/candidate-test.component';

export const routes: Routes = [
  { path: '', component: AppDashboardComponent, title: 'Dashboard' },
  { path: 'candidates', component: CandidatesListComponent, title: 'Candidates' },
  { path: 'candidates/new', component: NewCandidateComponent, title: 'New Candidate' },
  { path: 'candidates/:id', component: CandidateDetailComponent, title: 'Candidate Detail' },
  { path: 'candidates/:id/test', component: CandidateTestComponent, title: 'Technical Test' },
  { path: '**', redirectTo: '' }
];
