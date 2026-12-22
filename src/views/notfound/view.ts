import { css, html } from 'lit';
import { Component } from '../../litutil/Component.ts';
import '../../components/ViewLayout.ts';

export class NotFound extends Component {
	static styles = css`
		.view {
			display: flex;
			flex-direction: column;
			justify-content: center;
			align-items: center;
			gap: 1rem;
			width: 100%;
			height: 100%;
			font-size: 1.5rem;
		}
	`;

	render() {
		return html`
			<div class="view">
				<p>404 - Page not found</p>
			</div>
		`;
	}
}

customElements.define('ls-not-found-view', NotFound);
