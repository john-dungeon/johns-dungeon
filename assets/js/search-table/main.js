import { intOr, t } from './utils.js';
import { prepareColumns } from './columns.js';
import { readRecords, flagUnlisted, compareRecords } from './records.js';
import { createQueryParser, matchesQuery } from './query.js';
import { newFilters, matchesFilters, activeFilterCount } from './filters.js';
import { buildPanel } from './panel.js';
import { createDialog } from './dialog.js';
import { watchHash } from './deeplink.js';

const SHARED_LISTS = globalThis.SITE_LISTS || {};

function init(root) {
  if (root.dataset.ready) return;
  root.dataset.ready = 'true';

  const config = JSON.parse(root.dataset.config);
  const lists = { ...SHARED_LISTS, ...JSON.parse(root.dataset.lists || '{}') };
  const { columns, byKey, nameKey, tagCol } = prepareColumns(config, lists);

  const limits = {
    min: intOr(config.limit_min, 50),
    max: intOr(config.limit_max, 1000),
    step: intOr(config.limit_step, 50)
  };

  const state = {
    filters: newFilters(),
    limit: Math.min(limits.max, Math.max(limits.min, intOr(config.limit_default, 500))),
    sortKey: byKey[config.default_sort] ? config.default_sort : nameKey,
    sortDir: config.default_dir === 'desc' ? -1 : 1
  };

  const table = root.querySelector('.st-table');
  const body = table.tBodies[0];
  const search = root.querySelector('.st-search');
  const count = root.querySelector('.st-count');
  const empty = root.querySelector('.st-empty');
  const filterToggle = root.querySelector('.st-filter-toggle');
  const filterPanel = root.querySelector('.st-filter-panel');
  const openItem = createDialog(root, tagCol);

  const records = readRecords(body, columns);
  flagUnlisted(records, columns);
  const parseQuery = createQueryParser(columns, nameKey);

  function updateHeaders() {
    table.tHead.querySelectorAll('th[data-key]').forEach(th => {
      let ariaSort = 'none';
      if (th.dataset.key === state.sortKey) {
        ariaSort = state.sortDir === 1 ? 'ascending' : 'descending';
      }
      th.setAttribute('aria-sort', ariaSort);
    });
  }

  function render() {
    const terms = parseQuery(search.value);
    const matched = records
      .filter(rec => matchesQuery(rec, terms, byKey) && matchesFilters(rec, state.filters, byKey))
      .sort((a, b) => compareRecords(a, b, state.sortKey, state.sortDir, nameKey));
    const shown = matched.slice(0, state.limit);

    const fragment = document.createDocumentFragment();
    shown.forEach(rec => fragment.appendChild(rec.row));
    body.textContent = '';
    body.appendChild(fragment);

    let text = t('table_showing', {
      shown: shown.length,
      total: matched.length,
      noun: config.noun || t('table_noun')
    });
    if (matched.length !== records.length) text += t('table_filtered', { all: records.length });
    if (shown.length < matched.length && state.limit < limits.max) text += t('table_raise_limit');
    count.textContent = text;
    empty.hidden = matched.length !== 0;

    const active = activeFilterCount(state.filters);
    filterToggle.textContent = active ? t('table_filter_active', { count: active }) : t('table_filter');
    updateHeaders();
  }

  body.addEventListener('click', event => {
    const row = event.target.closest('tr');
    if (row) openItem(row);
  });

  body.addEventListener('keydown', event => {
    if ((event.key === 'Enter' || event.key === ' ') && event.target.tagName === 'TR') {
      event.preventDefault();
      openItem(event.target);
    }
  });

  table.tHead.addEventListener('click', event => {
    const th = event.target.closest('th');
    const key = th && th.dataset.key;
    if (!key) return;
    if (key === state.sortKey) {
      state.sortDir = -state.sortDir;
    } else {
      state.sortKey = key;
      state.sortDir = 1;
    }
    render();
  });

  filterToggle.addEventListener('click', () => {
    const opening = filterPanel.hidden;
    filterPanel.hidden = !opening;
    filterToggle.setAttribute('aria-expanded', opening ? 'true' : 'false');
  });

  search.addEventListener('input', render);

  buildPanel(filterPanel, { columns, state, limits, onChange: render });
  render();
  watchHash(root, records, openItem);
}

document.querySelectorAll('.search-table').forEach(init);
