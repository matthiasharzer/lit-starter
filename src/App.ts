import './components/Background.ts';
import { Router } from '@lit-labs/router';
import { css, html } from 'lit';
import { Component } from './litutil/Component.ts';
import 'urlpattern-polyfill';

export class App extends Component {
	static styles = css`
		:host {
			display: flex;
			flex-direction: column;
			overflow-y: auto;
			scrollbar-gutter: stable both-edges;

			width: 100%;
			height: 100%;
			min-height: 100dvh;
		}

		main {
			flex: 1;
			display: flex;
			flex-direction: column;
			justify-content: safe center;

			width: 100%;
		}

		ls-background {
			z-index: -1;
		}
	`;

	private router = new Router(this, [
		{
			path: '/',
			render: () => html`<ls-root-view></ls-root-view>`,
			enter: async () => {
				await import('./views/root/view.ts');
				return true;
			},
		},
		{
			path: '/*',
			render: () => html`<ls-not-found-view></ls-not-found-view>`,
			enter: async () => {
				await import('./views/notfound/view.ts');
				return true;
			},
		},
	]);

	render() {
		return html`
			<ls-background></ls-background>
			<main>
				${this.router.outlet()}
			</main>
		`;
	}
}

customElements.define('ls-app', App);
