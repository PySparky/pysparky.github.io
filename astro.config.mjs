import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import path from 'node:path';

import starlight from '@astrojs/starlight';
import { defineConfig } from 'astro/config';
import starlightPydocs, { pydocsSidebarGroup } from 'starlight-pydocs';

const root = import.meta.dirname;
const manifest = JSON.parse(
	readFileSync(new URL('./public/api-sources.json', import.meta.url), 'utf8'),
);

const apiPackages = manifest.packages.map((source) => {
	const checkout = path.resolve(root, '.api-sources', source.checkout);
	const revision = execFileSync('git', ['-C', checkout, 'rev-parse', 'HEAD'], {
		encoding: 'utf8',
	}).trim();
	if (revision !== source.revision) {
		throw new Error(
				`${source.repository} is at ${revision}; expected pinned revision ${source.revision}. Run mise run docs:sources.`,
		);
	}
	return {
		name: source.name,
		label: `${source.distribution} ${source.version}`,
		search: [path.relative(root, path.join(checkout, source.search))],
		base: `api/${source.distribution}`,
		docstringStyle: source.docstringStyle ?? 'google',
		sourceLink: {
			host: 'github',
			repo: source.repository,
			ref: revision,
			root: path.relative(root, checkout),
		},
	};
});

export default defineConfig({
	site: 'https://pysparky.github.io',
	integrations: [
		starlight({
			title: 'PySparky',
			description: 'Practical engineering guidance for native PySpark.',
				social: [
					{ icon: 'github', label: 'GitHub', href: 'https://github.com/PySparky' },
				],
			sidebar: [
				{ label: 'Home', link: '/' },
					{ label: 'Learn', items: [{ autogenerate: { directory: 'learn' } }] },
				{ label: 'Engineering handbook', link: '/handbook/' },
				{ label: 'Cookbook', link: '/cookbook/' },
				{ label: 'Libraries', link: '/libraries/' },
					{ label: 'Development', items: [{ autogenerate: { directory: 'development' } }] },
				{ label: 'Python API reference', link: '/api/' },
				{ label: 'Contributing', link: '/contribute/' },
				{
					label: 'About',
					items: [
						{ label: 'Licensing', link: '/about/licensing/' },
						{ label: 'Third-party notices', link: '/about/third-party-notices/' },
					],
				},
				{ label: 'Python API reference', items: [pydocsSidebarGroup] },
			],
			plugins: [
				starlightPydocs({
					packages: apiPackages,
					runner: {
						command: [
							'uv',
							'run',
							'--locked',
							'--group',
							'docs',
							'--python',
							'3.11',
							'griffe',
						],
					},
					inventories: ['python'],
					pythonInventory: false,
					publishInventory: true,
					symbolSearch: true,
					llmsTxt: true,
					pageMarkdown: true,
				}),
			],
		}),
	],
});
