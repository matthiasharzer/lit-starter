import '../../components/ViewLayout.ts';
import { html } from 'lit';
import { Component } from '../../litutil/Component.ts';

export class RootView extends Component {
	render() {
		return html`
			<ls-view-layout>
				<span slot="title">Welcome to lit-starter</span>
				This is a starter template for building web applications using Lit and TypeScript. It includes a basic project structure, build configuration, and some example components to help you get started quickly.
			</ls-view-layout>
		`;
	}
}

customElements.define('ls-root-view', RootView);
