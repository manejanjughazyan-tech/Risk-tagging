html_content = """<!DOCTYPE html>
<html lang="hy">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>TotoGaming Risk Management — Player Categorization & Tagging System</title>
  <style>
    :root {
      --bg-body: #111317;
      --bg-card: #181B20;
      --bg-row: #1E2229;
      --bg-hover: #252A33;
      --border-color: #2C313A;
      --orange: #FF5500;
      --orange-hover: #E04B00;
      --orange-glow: rgba(255, 85, 0, 0.28);
      --text-main: #F8FAFC;
      --text-secondary: #94A3B8;
      --text-muted: #64748B;
      --green: #10B981;
      --green-bg: rgba(16, 185, 129, 0.14);
      --amber: #F59E0B;
      --amber-bg: rgba(245, 158, 11, 0.14);
      --red: #EF4444;
      --red-bg: rgba(239, 68, 68, 0.14);
      --purple: #A855F7;
      --purple-bg: rgba(168, 85, 247, 0.14);
      --blue: #3B82F6;
      --blue-bg: rgba(59, 130, 246, 0.14);
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans Armenian", Helvetica, Arial, sans-serif;
      background-color: var(--bg-body);
      color: var(--text-main);
      line-height: 1.5;
      font-size: 14px;
      padding: 24px 16px 60px;
    }

    .container {
      max-width: 1360px;
      margin: 0 auto;
    }

    /* HEADER */
    .header {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      margin-bottom: 24px;
      padding-bottom: 20px;
      border-bottom: 1px solid var(--border-color);
    }

    .brand-group {
      display: flex;
      align-items: center;
      gap: 16px;
      flex-wrap: wrap;
    }

    .brand-badge {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: rgba(255, 85, 0, 0.12);
      border: 1px solid rgba(255, 85, 0, 0.45);
      color: var(--orange);
      padding: 8px 14px;
      border-radius: 8px;
      font-weight: 800;
      font-size: 13px;
      letter-spacing: 0.6px;
      box-shadow: 0 0 18px rgba(255, 85, 0, 0.15);
    }

    .brand-badge span.divider {
      color: #475569;
      font-weight: 400;
    }

    .brand-badge span.risk-txt {
      color: #FFFFFF;
    }

    .header-title h1 {
      font-size: 20px;
      font-weight: 700;
      color: #FFFFFF;
      letter-spacing: -0.2px;
    }

    .header-title p {
      font-size: 13px;
      color: var(--text-secondary);
      margin-top: 2px;
    }

    .header-actions {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .lang-toggle {
      display: inline-flex;
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 3px;
      gap: 2px;
    }

    .lang-btn {
      padding: 6px 12px;
      border: none;
      border-radius: 6px;
      background: transparent;
      color: var(--text-secondary);
      font-size: 12px;
      font-weight: 800;
      cursor: pointer;
      transition: all 0.15s ease;
    }

    .lang-btn:hover {
      color: #FFFFFF;
    }

    .lang-btn.active {
      background: var(--orange);
      color: #FFFFFF;
      box-shadow: 0 2px 8px var(--orange-glow);
    }

    .btn-export {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      color: var(--text-main);
      padding: 10px 16px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s ease;
    }

    .btn-export:hover {
      border-color: var(--orange);
      color: var(--orange);
      background: rgba(255, 85, 0, 0.08);
    }

    /* KPI ROW */
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 16px;
      margin-bottom: 24px;
    }

    @media (max-width: 960px) {
      .kpi-grid {
        grid-template-columns: repeat(2, 1fr);
      }
    }

    @media (max-width: 540px) {
      .kpi-grid {
        grid-template-columns: 1fr;
      }
    }

    .kpi-card {
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 18px 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      cursor: pointer;
      transition: all 0.2s ease;
    }

    .kpi-card:hover {
      border-color: var(--orange);
      transform: translateY(-2px);
      box-shadow: 0 6px 20px rgba(0, 0, 0, 0.35);
    }

    .kpi-info .kpi-label {
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.8px;
      color: var(--text-secondary);
      margin-bottom: 6px;
    }

    .kpi-info .kpi-value {
      font-size: 24px;
      font-weight: 800;
      color: #FFFFFF;
      line-height: 1.15;
    }

    .kpi-info .kpi-sub {
      font-size: 12px;
      font-weight: 600;
      margin-top: 6px;
    }

    .kpi-icon {
      width: 44px;
      height: 44px;
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      background: var(--bg-row);
      border: 1px solid var(--border-color);
      flex-shrink: 0;
    }

    /* TABS BAR */
    .tabs-bar {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 8px;
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      padding: 6px;
      border-radius: 12px;
      margin-bottom: 20px;
    }

    @media (max-width: 768px) {
      .tabs-bar {
        grid-template-columns: 1fr;
      }
    }

    .tab-btn {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      padding: 12px 16px;
      border-radius: 8px;
      border: none;
      background: transparent;
      color: var(--text-secondary);
      font-size: 14px;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.2s ease;
    }

    .tab-btn:hover {
      color: #FFFFFF;
      background: var(--bg-row);
    }

    .tab-btn.active {
      background: var(--orange);
      color: #FFFFFF;
      box-shadow: 0 4px 14px var(--orange-glow);
    }

    .tab-panel {
      display: none;
    }

    .tab-panel.active {
      display: block;
    }

    /* FILTER TOOLBAR */
    .filter-bar {
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 14px 18px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
      margin-bottom: 20px;
    }

    .search-box {
      position: relative;
      flex: 1 1 280px;
      max-width: 400px;
    }

    .search-box svg {
      position: absolute;
      left: 12px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-secondary);
    }

    .search-box input {
      width: 100%;
      background: var(--bg-body);
      border: 1px solid var(--border-color);
      color: #FFFFFF;
      padding: 9px 12px 9px 36px;
      border-radius: 8px;
      font-size: 13px;
      outline: none;
      transition: border-color 0.2s;
    }

    .search-box input:focus {
      border-color: var(--orange);
    }

    .filter-controls {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
    }

    .filter-label {
      font-size: 12px;
      color: var(--text-secondary);
      margin-right: 4px;
    }

    .pill-btn {
      padding: 6px 12px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 700;
      border: 1px solid var(--border-color);
      background: var(--bg-row);
      color: var(--text-secondary);
      cursor: pointer;
      transition: all 0.15s ease;
    }

    .pill-btn:hover {
      border-color: #475569;
      color: #FFFFFF;
    }

    .pill-btn.active {
      background: var(--orange);
      border-color: var(--orange);
      color: #FFFFFF;
    }

    .accordion-actions {
      display: flex;
      gap: 6px;
      border-left: 1px solid var(--border-color);
      padding-left: 10px;
    }

    /* CATEGORY ACCORDION CARDS */
    .category-card {
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 12px;
      margin-bottom: 16px;
      overflow: hidden;
      border-left: 4px solid var(--orange);
    }

    .category-card.cat-crimson { border-left-color: var(--red); }
    .category-card.cat-purple  { border-left-color: var(--purple); }
    .category-card.cat-emerald { border-left-color: var(--green); }

    .category-header {
      padding: 16px 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      cursor: pointer;
      user-select: none;
      transition: background 0.15s ease;
    }

    .category-header:hover {
      background: rgba(255, 255, 255, 0.02);
    }

    .cat-title-wrap {
      display: flex;
      flex-direction: column;
      gap: 4px;
    }

    .cat-badge-row {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .cat-badge {
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 0.8px;
      padding: 2px 8px;
      border-radius: 4px;
      background: rgba(255, 85, 0, 0.16);
      color: var(--orange);
      border: 1px solid rgba(255, 85, 0, 0.35);
    }

    .cat-crimson .cat-badge {
      background: var(--red-bg);
      color: var(--red);
      border-color: rgba(239, 68, 68, 0.35);
    }

    .cat-purple .cat-badge {
      background: var(--purple-bg);
      color: var(--purple);
      border-color: rgba(168, 85, 247, 0.35);
    }

    .cat-emerald .cat-badge {
      background: var(--green-bg);
      color: var(--green);
      border-color: rgba(16, 185, 129, 0.35);
    }

    .category-header h2 {
      font-size: 16px;
      font-weight: 800;
      color: #FFFFFF;
      letter-spacing: 0.3px;
    }

    .category-header p {
      font-size: 13px;
      color: var(--text-secondary);
    }

    .cat-right {
      display: flex;
      align-items: center;
      gap: 12px;
      flex-shrink: 0;
    }

    .tag-count-pill {
      padding: 4px 12px;
      border-radius: 999px;
      font-size: 12px;
      font-weight: 700;
      background: rgba(255, 85, 0, 0.12);
      color: var(--orange);
      border: 1px solid rgba(255, 85, 0, 0.35);
    }

    .cat-crimson .tag-count-pill {
      background: var(--red-bg);
      color: var(--red);
      border-color: rgba(239, 68, 68, 0.35);
    }

    .cat-purple .tag-count-pill {
      background: var(--purple-bg);
      color: var(--purple);
      border-color: rgba(168, 85, 247, 0.35);
    }

    .cat-emerald .tag-count-pill {
      background: var(--green-bg);
      color: var(--green);
      border-color: rgba(16, 185, 129, 0.35);
    }

    .chevron-btn {
      width: 30px;
      height: 30px;
      border-radius: 6px;
      background: var(--bg-row);
      border: 1px solid var(--border-color);
      display: flex;
      align-items: center;
      justify-content: center;
      color: var(--text-secondary);
      transition: transform 0.2s ease;
    }

    .category-card.collapsed .chevron-btn {
      transform: rotate(-90deg);
    }

    .category-body {
      padding: 0 20px 18px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .category-card.collapsed .category-body {
      display: none;
    }

    /* TAG ITEM ROW */
    .tag-item {
      background: var(--bg-row);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      padding: 14px 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      transition: all 0.15s ease;
    }

    .tag-item:hover {
      border-color: var(--orange);
      background: var(--bg-hover);
    }

    .tag-main {
      display: flex;
      flex-direction: column;
      gap: 4px;
    }

    .tag-title-row {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .tag-label-badge {
      font-size: 11px;
      font-weight: 800;
      padding: 2px 7px;
      border-radius: 4px;
      background: #111317;
      color: var(--orange);
      border: 1px solid var(--border-color);
    }

    .tag-name {
      font-size: 15px;
      font-weight: 700;
      color: #FFFFFF;
    }

    .tag-desc {
      font-size: 13px;
      color: var(--text-secondary);
    }

    .tag-trigger {
      font-size: 12px;
      color: var(--text-muted);
      margin-top: 2px;
    }

    .tag-trigger strong {
      color: var(--orange);
      font-weight: 600;
    }

    .sub-methods-list {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      margin-top: 6px;
    }

    .sub-method-pill {
      font-size: 11px;
      font-weight: 600;
      padding: 3px 9px;
      border-radius: 5px;
      background: rgba(16, 185, 129, 0.12);
      color: #A7F3D0;
      border: 1px solid rgba(16, 185, 129, 0.35);
    }

    .tag-meta-right {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-shrink: 0;
    }

    .risk-badge {
      padding: 4px 10px;
      border-radius: 6px;
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 0.5px;
      text-transform: uppercase;
    }

    .risk-critical { background: var(--red-bg); color: var(--red); border: 1px solid rgba(239, 68, 68, 0.35); }
    .risk-high     { background: rgba(255, 85, 0, 0.15); color: var(--orange); border: 1px solid rgba(255, 85, 0, 0.35); }
    .risk-medium   { background: var(--amber-bg); color: var(--amber); border: 1px solid rgba(245, 158, 11, 0.35); }
    .risk-warning  { background: var(--purple-bg); color: var(--purple); border: 1px solid rgba(168, 85, 247, 0.35); }
    .risk-process  { background: var(--green-bg); color: var(--green); border: 1px solid rgba(16, 185, 129, 0.35); }

    .sim-shortcut {
      font-size: 12px;
      font-weight: 600;
      color: var(--text-secondary);
      padding: 5px 10px;
      border-radius: 6px;
      background: #111317;
      border: 1px solid var(--border-color);
      cursor: pointer;
      transition: all 0.15s ease;
    }

    .sim-shortcut:hover {
      color: #FFFFFF;
      border-color: var(--orange);
      background: var(--orange);
    }

    /* TAB 2: LIVE FLOW SIMULATOR */
    .sim-layout {
      display: grid;
      grid-template-columns: 1.45fr 1fr;
      gap: 20px;
      align-items: start;
    }

    @media (max-width: 1024px) {
      .sim-layout {
        grid-template-columns: 1fr;
      }
    }

    .panel-box {
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 20px;
    }

    .panel-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 14px;
      padding-bottom: 12px;
      border-bottom: 1px solid var(--border-color);
    }

    .panel-header h3 {
      font-size: 16px;
      font-weight: 700;
      color: #FFFFFF;
    }

    .btn-reset {
      background: var(--bg-row);
      border: 1px solid var(--border-color);
      color: var(--text-secondary);
      padding: 6px 12px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
    }

    .btn-reset:hover {
      border-color: var(--red);
      color: var(--red);
    }

    .presets-grid {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 8px;
      margin-bottom: 20px;
    }

    @media (max-width: 640px) {
      .presets-grid {
        grid-template-columns: 1fr;
      }
    }

    .preset-btn {
      text-align: left;
      background: var(--bg-row);
      border: 1px solid var(--border-color);
      color: var(--text-main);
      padding: 10px 12px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      transition: all 0.15s ease;
    }

    .preset-btn:hover {
      border-color: var(--orange);
      background: var(--bg-hover);
    }

    .preset-btn.active {
      background: var(--orange);
      border: 2px solid #FFFFFF;
      color: #FFFFFF;
      font-weight: 800;
      box-shadow: 0 0 18px var(--orange-glow);
    }

    .preset-active-tag {
      font-size: 10px;
      font-weight: 800;
      background: rgba(0, 0, 0, 0.35);
      padding: 2px 6px;
      border-radius: 4px;
      white-space: nowrap;
    }

    .sim-cat-group {
      background: var(--bg-body);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      padding: 14px;
      margin-bottom: 14px;
    }

    .sim-cat-title {
      font-size: 12px;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.6px;
      color: var(--orange);
      margin-bottom: 10px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .chips-wrap {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }

    .tag-chip {
      padding: 7px 12px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 600;
      background: var(--bg-row);
      border: 1px solid var(--border-color);
      color: var(--text-secondary);
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.15s ease;
    }

    .tag-chip:hover {
      border-color: #64748B;
      color: #FFFFFF;
    }

    .tag-chip.selected {
      background: var(--orange);
      border: 2px solid #FFFFFF;
      color: #FFFFFF;
      font-weight: 800;
      box-shadow: 0 0 14px var(--orange-glow);
    }

    .sub-select-box {
      margin-top: 12px;
      padding-top: 10px;
      border-top: 1px dashed var(--border-color);
    }

    .sub-select-label {
      font-size: 11px;
      font-weight: 700;
      color: var(--green);
      margin-bottom: 6px;
      display: block;
    }

    .sub-select {
      width: 100%;
      background: var(--bg-row);
      border: 1px solid var(--green);
      color: #FFFFFF;
      padding: 8px 10px;
      border-radius: 6px;
      font-size: 13px;
      outline: none;
    }

    /* DECISION ENGINE OUTPUT */
    .sticky-engine {
      position: sticky;
      top: 20px;
    }

    .result-card {
      background: var(--bg-body);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      padding: 14px 16px;
      margin-bottom: 14px;
    }

    .result-label {
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.7px;
      color: var(--text-secondary);
      margin-bottom: 6px;
    }

    .state-pill {
      display: inline-block;
      padding: 6px 14px;
      border-radius: 8px;
      font-size: 15px;
      font-weight: 800;
    }

    .state-active   { background: var(--green-bg); color: var(--green); border: 1px solid rgba(16, 185, 129, 0.4); }
    .state-tx-block { background: var(--amber-bg); color: var(--amber); border: 1px solid rgba(245, 158, 11, 0.4); }
    .state-blocked  { background: var(--red-bg); color: var(--red); border: 1px solid rgba(239, 68, 68, 0.4); }
    .state-deleted  { background: rgba(148, 163, 184, 0.18); color: #E2E8F0; border: 1px solid rgba(148, 163, 184, 0.45); }

    .reason-text {
      font-size: 15px;
      font-weight: 700;
      color: #FFFFFF;
    }

    .ref-input {
      width: 100%;
      background: var(--bg-row);
      border: 1px solid var(--border-color);
      color: #FFFFFF;
      padding: 9px 12px;
      border-radius: 8px;
      font-size: 13px;
      margin-top: 4px;
      outline: none;
    }

    .ref-input:focus {
      border-color: var(--orange);
    }

    .crm-box {
      background: #0B0D10;
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 12px;
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 12px;
      color: #E2E8F0;
      white-space: pre-wrap;
      word-break: break-word;
      margin-top: 8px;
    }

    .btn-copy {
      width: 100%;
      margin-top: 10px;
      background: var(--orange);
      border: none;
      color: #FFFFFF;
      padding: 10px 14px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 700;
      cursor: pointer;
      transition: background 0.15s;
    }

    .btn-copy:hover {
      background: var(--orange-hover);
    }

    /* TAB 3: SOP MATRIX TABLE */
    .table-wrap {
      overflow-x: auto;
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 12px;
    }

    table {
      width: 100%;
      border-collapse: collapse;
      min-width: 920px;
    }

    th {
      background: var(--bg-row);
      color: var(--text-secondary);
      font-size: 12px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.6px;
      text-align: left;
      padding: 14px 16px;
      border-bottom: 1px solid var(--border-color);
    }

    td {
      padding: 14px 16px;
      border-bottom: 1px solid var(--border-color);
      vertical-align: middle;
      font-size: 13px;
    }

    tr:last-child td {
      border-bottom: none;
    }

    tr:hover td {
      background: rgba(255, 255, 255, 0.02);
    }

    .row-num {
      color: var(--orange);
      font-weight: 800;
      font-size: 14px;
      width: 40px;
    }

    .sop-title {
      font-size: 14px;
      font-weight: 700;
      color: #FFFFFF;
    }

    .sop-sub {
      font-size: 12px;
      color: var(--text-secondary);
      margin-top: 2px;
    }

    .matrix-tag-badge {
      display: inline-block;
      background: var(--bg-row);
      border: 1px solid var(--border-color);
      color: #E2E8F0;
      padding: 4px 9px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 600;
      margin: 2px 4px 2px 0;
    }

    .ref-code {
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      color: var(--amber);
      font-weight: 700;
      font-size: 12px;
    }

    @media print {
      body { background: #FFFFFF; color: #000000; padding: 0; }
      .btn-export, .lang-toggle, .tabs-bar, .filter-bar, .sim-shortcut { display: none !important; }
      .tab-panel { display: block !important; margin-bottom: 24px; }
      .category-card.collapsed .category-body { display: flex !important; }
      .kpi-card, .category-card, .panel-box, .table-wrap { border: 1px solid #CBD5E1; background: #FFFFFF; color: #000000; }
      .kpi-value, .category-header h2, .tag-name, .sop-title, th, td { color: #000000 !important; }
    }
  </style>
</head>
<body>
  <div class="container">
    <!-- HEADER -->
    <header class="header">
      <div class="brand-group">
        <div class="brand-badge">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
            <line x1="12" y1="8" x2="12" y2="12"/>
            <line x1="12" y1="16" x2="12.01" y2="16"/>
          </svg>
          <span>TOTOGAMING</span>
          <span class="divider">|</span>
          <span class="risk-txt">RISK</span>
        </div>
        <div class="header-title">
          <h1>Player Categorization &amp; Tagging System</h1>
          <p id="headerSubtitle">Հաճախորդների թեգավորման, սեգմենտավորման և ֆռոդի կանխարգելման միասնական 24/7 համակարգ</p>
        </div>
      </div>
      <div class="header-actions">
        <div class="lang-toggle" role="group" aria-label="Language Switcher">
          <button type="button" class="lang-btn active" id="lang-hy" onclick="setLanguage('hy')">ՀԱՅ</button>
          <button type="button" class="lang-btn" id="lang-en" onclick="setLanguage('en')">ENG</button>
        </div>
        <button class="btn-export" onclick="window.print()">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <polyline points="6 9 6 2 18 2 18 9"/>
            <path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/>
            <rect x="6" y="14" width="12" height="8"/>
          </svg>
          <span id="exportBtnText">Տպել / Export PDF</span>
        </button>
      </div>
    </header>

    <!-- KPI CARDS -->
    <section class="kpi-grid">
      <div class="kpi-card" id="kpiCard1" onclick="goToCategoriesCollapsed()" title="Սեղմեք՝ կատեգորիաների ցանկը տեսնելու համար">
        <div class="kpi-info">
          <div class="kpi-label" id="kpiLabel1">ԿԱՏԵԳՈՐԻԱՆԵՐ</div>
          <div class="kpi-value" id="kpiValue1">4 Կատեգորիա</div>
          <div class="kpi-sub" id="kpiSub1" style="color: var(--orange);">Հիմնական բաժիններ</div>
        </div>
        <div class="kpi-icon" style="color: var(--orange);">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <polygon points="12 2 2 7 12 12 22 7 12 2"/>
            <polyline points="2 17 12 22 22 17"/>
            <polyline points="2 12 12 17 22 12"/>
          </svg>
        </div>
      </div>

      <div class="kpi-card" id="kpiCard2" onclick="goToTagsExpanded()" title="Սեղմեք՝ բոլոր 19 թեգերը բացելու համար">
        <div class="kpi-info">
          <div class="kpi-label" id="kpiLabel2">ՍՏԱՆԴԱՐՏ ԹԵԳԵՐ</div>
          <div class="kpi-value" id="kpiValue2">19 Թեգ</div>
          <div class="kpi-sub" id="kpiSub2" style="color: var(--amber);">Multi-Tag System</div>
        </div>
        <div class="kpi-icon" style="color: var(--amber);">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M20.59 13.41l-7.17 7.17a2 2 0 0 1-2.83 0L2 12V2h10l8.59 8.59a2 2 0 0 1 0 2.82z"/>
            <line x1="7" y1="7" x2="7.01" y2="7"/>
          </svg>
        </div>
      </div>

      <div class="kpi-card" id="kpiCard3" onclick="switchTab('simulator')" title="Անցնել Live Flow Սիմուլյատոր">
        <div class="kpi-info">
          <div class="kpi-label" id="kpiLabel3">ՖՌՈԴԻ ԸՆԴԳՐԿՈՒՄ</div>
          <div class="kpi-value" id="kpiValue3">100% Ծածկույթ</div>
          <div class="kpi-sub" id="kpiSub3" style="color: var(--purple);">Product + KYC + Network</div>
        </div>
        <div class="kpi-icon" style="color: var(--purple);">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
            <polyline points="9 12 11 14 15 10"/>
          </svg>
        </div>
      </div>

      <div class="kpi-card" id="kpiCard4" onclick="switchTab('matrix')" title="Անցնել SOP Matrix քարտեզ">
        <div class="kpi-info">
          <div class="kpi-label" id="kpiLabel4">ՍՏԱՆԴԱՐՏ SOP</div>
          <div class="kpi-value" id="kpiValue4">10 Սցենար</div>
          <div class="kpi-sub" id="kpiSub4" style="color: var(--green);">24/7 SOP Flow</div>
        </div>
        <div class="kpi-icon" style="color: var(--green);">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <rect x="3" y="3" width="7" height="7" rx="1"/>
            <rect x="14" y="14" width="7" height="7" rx="1"/>
            <path d="M10 6.5h4a2 2 0 0 1 2 2v5.5"/>
          </svg>
        </div>
      </div>
    </section>

    <!-- NAVIGATION TABS -->
    <nav class="tabs-bar">
      <button class="tab-btn active" id="tab-btn-taxonomy" onclick="switchTab('taxonomy')">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <rect x="3" y="3" width="18" height="18" rx="2"/>
          <line x1="3" y1="9" x2="21" y2="9"/>
          <line x1="9" y1="21" x2="9" y2="9"/>
        </svg>
        <span id="tabTextTaxonomy">1. Taxonomy Explorer (Կատեգորիաներ և Թեգեր)</span>
      </button>
      <button class="tab-btn" id="tab-btn-simulator" onclick="switchTab('simulator')">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <rect x="4" y="4" width="16" height="16" rx="2"/>
          <rect x="9" y="9" width="6" height="6"/>
        </svg>
        <span id="tabTextSimulator">2. Live Flow Simulator (Սիմուլյատոր)</span>
      </button>
      <button class="tab-btn" id="tab-btn-matrix" onclick="switchTab('matrix')">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
          <polyline points="14 2 14 8 20 8"/>
          <line x1="16" y1="13" x2="8" y2="13"/>
          <line x1="16" y1="17" x2="8" y2="17"/>
        </svg>
        <span id="tabTextMatrix">3. SOP Matrix (Գործառնական Քարտեզ)</span>
      </button>
    </nav>

    <!-- TAB 1: TAXONOMY EXPLORER -->
    <div class="tab-panel active" id="panel-taxonomy">
      <div class="filter-bar">
        <div class="search-box">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="11" cy="11" r="8"/>
            <line x1="21" y1="21" x2="16.65" y2="16.65"/>
          </svg>
          <input type="text" id="taxonomySearch" placeholder="Փնտրել թեգ (օր. Live Casino, P2P, Verification, Photoshop)..." oninput="renderTaxonomy()" />
        </div>
        <div class="filter-controls">
          <span class="filter-label" id="riskFilterLabel">Ռիսկի մակարդակ՝</span>
          <button class="pill-btn active" id="filterAllBtn" onclick="setRiskFilter('ALL', this)">Բոլորը</button>
          <button class="pill-btn" onclick="setRiskFilter('Critical', this)" style="color: var(--red);">Critical</button>
          <button class="pill-btn" onclick="setRiskFilter('High', this)" style="color: var(--orange);">High</button>
          <button class="pill-btn" onclick="setRiskFilter('Medium', this)" style="color: var(--amber);">Medium</button>
          <button class="pill-btn" onclick="setRiskFilter('Warning', this)" style="color: var(--purple);">Warning</button>
          <button class="pill-btn" onclick="setRiskFilter('Tool/Process', this)" style="color: var(--green);">Tool/Process</button>
          <div class="accordion-actions">
            <button class="pill-btn" id="expandAllBtn" onclick="toggleAllCategories(false)">Բացել բոլորը</button>
            <button class="pill-btn" id="collapseAllBtn" onclick="toggleAllCategories(true)">Փակել բոլորը</button>
          </div>
        </div>
      </div>

      <div id="taxonomyContainer"></div>
    </div>

    <!-- TAB 2: LIVE FLOW SIMULATOR -->
    <div class="tab-panel" id="panel-simulator">
      <div class="sim-layout">
        <div class="panel-box">
          <div class="panel-header">
            <h3 id="simPresetsTitle">Արագ Սցենարներ (Standard SOP Presets)</h3>
            <button class="btn-reset" id="resetBtn" onclick="resetSimulator()">Մաքրել (Reset)</button>
          </div>
          <div class="presets-grid" id="presetsContainer"></div>

          <div class="panel-header" style="margin-top: 10px;">
            <h3 id="simSelectTagsTitle">Ընտրեք թեգերը ըստ կատեգորիաների</h3>
          </div>
          <div id="simulatorTagsContainer"></div>
        </div>

        <div class="panel-box sticky-engine">
          <div class="panel-header">
            <h3 id="engineTitle">Decision Engine (Սիմուլյացիայի Արդյունք)</h3>
          </div>

          <div class="result-card">
            <div class="result-label" id="engineStateLabel">Account State (Հաշվի Կարգավիճակ)</div>
            <div id="engineState"></div>
          </div>

          <div class="result-card">
            <div class="result-label" id="engineReasonLabel">System Reason (Համակարգային Պատճառ)</div>
            <div class="reason-text" id="engineReason">—</div>
          </div>

          <div class="result-card">
            <div class="result-label"><span id="engineSelectedLabel">Ընտրված Թեգեր</span> (<span id="selectedCount">0</span>)</div>
            <div class="chips-wrap" id="engineSelectedTags" style="margin-top: 6px;"></div>
          </div>

          <div class="result-card">
            <div class="result-label">Reference / Ticket ID / Linked IDs</div>
            <input type="text" class="ref-input" id="refInput" value="TG-258940" oninput="updateEngine()" placeholder="Օր. TG-258940 կամ Linked IDs..." />
          </div>

          <div class="result-card" style="margin-bottom: 0;">
            <div class="result-label" id="engineNoteLabel">Գեներացված Casino Risk Նոթ (Standard Note)</div>
            <div class="crm-box" id="crmOutput"></div>
            <button class="btn-copy" id="copyBtn" onclick="copyCrmNote()">Պատճենել Casino Risk Նոթը (Copy Note)</button>
          </div>
        </div>
      </div>
    </div>

    <!-- TAB 3: SOP MATRIX -->
    <div class="tab-panel" id="panel-matrix">
      <div class="filter-bar">
        <div class="search-box">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="11" cy="11" r="8"/>
            <line x1="21" y1="21" x2="16.65" y2="16.65"/>
          </svg>
          <input type="text" id="matrixSearch" placeholder="Փնտրել սցենար, թեգ կամ կարգավիճակ..." oninput="renderMatrix()" />
        </div>
      </div>

      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>#</th>
              <th id="thScenario">Սցենար (Case Scenario)</th>
              <th>Account State</th>
              <th>System Reason</th>
              <th id="thTags">Պարտադիր Թեգեր (Multi-Tag Combination)</th>
              <th id="thRef">Reference Ֆորմատ</th>
            </tr>
          </thead>
          <tbody id="matrixBody"></tbody>
        </table>
      </div>
    </div>
  </div>

  <script>
    const I18N = {
      hy: {
        headerSubtitle: "Հաճախորդների թեգավորման, սեգմենտավորման և ֆռոդի կանխարգելման միասնական 24/7 համակարգ",
        exportBtn: "Տպել / Export PDF",
        kpi1Title: "Սեղմեք՝ կատեգորիաների ցանկը տեսնելու համար",
        kpi1Label: "ԿԱՏԵԳՈՐԻԱՆԵՐ",
        kpi1Value: "4 Կատեգորիա",
        kpi1Sub: "Հիմնական բաժիններ",
        kpi2Title: "Սեղմեք՝ բոլոր 19 թեգերը բացելու համար",
        kpi2Label: "ՍՏԱՆԴԱՐՏ ԹԵԳԵՐ",
        kpi2Value: "19 Թեգ",
        kpi2Sub: "Multi-Tag System",
        kpi3Title: "Անցնել Live Flow Սիմուլյատոր",
        kpi3Label: "ՖՌՈԴԻ ԸՆԴԳՐԿՈՒՄ",
        kpi3Value: "100% Ծածկույթ",
        kpi3Sub: "Product + KYC + Network",
        kpi4Title: "Անցնել SOP Matrix քարտեզ",
        kpi4Label: "ՍՏԱՆԴԱՐՏ SOP",
        kpi4Value: "10 Սցենար",
        kpi4Sub: "24/7 SOP Flow",
        tabTaxonomy: "1. Taxonomy Explorer (Կատեգորիաներ և Թեգեր)",
        tabSimulator: "2. Live Flow Simulator (Սիմուլյատոր)",
        tabMatrix: "3. SOP Matrix (Գործառնական Քարտեզ)",
        taxonomySearchPlaceholder: "Փնտրել թեգ (օր. Live Casino, P2P, Verification, Photoshop)...",
        riskFilterLabel: "Ռիսկի մակարդակ՝",
        filterAll: "Բոլորը",
        expandAll: "Բացել բոլորը",
        collapseAll: "Փակել բոլորը",
        catBadge: "ԿԱՏԵԳՈՐԻԱ",
        tagBadge: "ԹԵԳ",
        tagCountSuffix: "Թեգ",
        simShortcut: "Սիմուլյացիա ➔",
        simPresetsTitle: "Արագ Սցենարներ (Standard SOP Presets)",
        resetBtn: "Մաքրել (Reset)",
        simSelectTagsTitle: "Ընտրեք թեգերը ըստ կատեգորիաների",
        activePresetBadge: "✓ ԱԿՏԻՎ",
        selectedSuffix: "ընտրված",
        subSelectLabel: "Ընտրեք վերիֆիկացիայի ենթատեսակը (Sub-type)՝",
        engineTitle: "Decision Engine (Սիմուլյացիայի Արդյունք)",
        engineStateLabel: "Account State (Հաշվի Կարգավիճակ)",
        engineReasonLabel: "System Reason (Համակարգային Պատճառ)",
        engineSelectedLabel: "Ընտրված Թեգեր",
        noTagSelected: "Թեգ ընտրված չէ",
        refPlaceholder: "Օր. TG-258940 կամ Linked IDs...",
        engineNoteLabel: "Գեներացված Casino Risk Նոթ (Standard Note)",
        copyBtn: "Պատճենել Casino Risk Նոթը (Copy Note)",
        copiedBtn: "✓ Պատճենված է (Copied!)",
        matrixSearchPlaceholder: "Փնտրել սցենար, թեգ կամ կարգավիճակ...",
        thScenario: "Սցենար (Case Scenario)",
        thTags: "Պարտադիր Թեգեր (Multi-Tag Combination)",
        thRef: "Reference Ֆորմատ"
      },
      en: {
        headerSubtitle: "Unified 24/7 Player Tagging, Segmentation & Fraud Prevention System",
        exportBtn: "Print / Export PDF",
        kpi1Title: "Click to view collapsed categories list",
        kpi1Label: "CATEGORIES",
        kpi1Value: "4 Categories",
        kpi1Sub: "Core Domains",
        kpi2Title: "Click to expand all 19 tags",
        kpi2Label: "STANDARD TAGS",
        kpi2Value: "19 Tags",
        kpi2Sub: "Multi-Tag System",
        kpi3Title: "Go to Live Flow Simulator",
        kpi3Label: "FRAUD COVERAGE",
        kpi3Value: "100% Coverage",
        kpi3Sub: "Product + KYC + Network",
        kpi4Title: "Go to SOP Matrix",
        kpi4Label: "STANDARD SOP",
        kpi4Value: "10 Scenarios",
        kpi4Sub: "24/7 SOP Flow",
        tabTaxonomy: "1. Taxonomy Explorer (Categories & Tags)",
        tabSimulator: "2. Live Flow Simulator",
        tabMatrix: "3. SOP Matrix (Operational Map)",
        taxonomySearchPlaceholder: "Search tag (e.g., Live Casino, P2P, Verification, Photoshop)...",
        riskFilterLabel: "Risk Level:",
        filterAll: "All",
        expandAll: "Expand All",
        collapseAll: "Collapse All",
        catBadge: "CATEGORY",
        tagBadge: "TAG",
        tagCountSuffix: "Tags",
        simShortcut: "Simulate ➔",
        simPresetsTitle: "Quick Scenarios (Standard SOP Presets)",
        resetBtn: "Reset",
        simSelectTagsTitle: "Select Tags by Category",
        activePresetBadge: "✓ ACTIVE",
        selectedSuffix: "selected",
        subSelectLabel: "Select Verification Sub-type:",
        engineTitle: "Decision Engine (Simulation Output)",
        engineStateLabel: "Account State",
        engineReasonLabel: "System Reason",
        engineSelectedLabel: "Selected Tags",
        noTagSelected: "No tags selected",
        refPlaceholder: "e.g., TG-258940 or Linked IDs...",
        engineNoteLabel: "Generated Casino Risk Note (Standard Note)",
        copyBtn: "Copy Casino Risk Note",
        copiedBtn: "✓ Copied!",
        matrixSearchPlaceholder: "Search scenario, tag, or status...",
        thScenario: "Case Scenario",
        thTags: "Required Tags (Multi-Tag Combination)",
        thRef: "Reference Format"
      }
    };

    const VERIFICATION_SUBTYPES = [
      "KYCAID Static Link",
      "Verification via Call",
      "Selfie with Current Date",
      "Potential VIP client without KYCaid verification",
      "Additional Verification Requested"
    ];

    const CATEGORIES = [
      {
        id: "cat-1",
        name: "CASINO PRODUCT & GAME FRAUD",
        subtitle: {
          hy: "Խաղային ուղղվածություն, ֆռոդ և խաղային սահմանափակումներ",
          en: "Gaming integrity, product fraud, and game-level restrictions"
        },
        theme: "",
        tags: [
          {
            name: "Live Casino Risk",
            desc: {
              hy: "Կասկածելի խաղադրույքներ կամ ստրատեգիաներ Live խաղերում (Roulette, Blackjack, Baccarat)",
              en: "Suspicious betting patterns or strategies in Live Casino games (Roulette, Blackjack, Baccarat)"
            },
            trigger: {
              hy: "Անոմալ խաղային վարքագիծ Live սեղաններին",
              en: "Anomalous gameplay behavior at Live Casino tables"
            },
            risk: "High"
          },
          {
            name: "Fast Games / Crash Risk",
            desc: {
              hy: "Անոմալ վարքագիծ և չարաշահում Fast / Crash խաղերում (Aviator, Mines և այլն)",
              en: "Anomalous behavior and abuse in Fast / Crash games (Aviator, Mines, etc.)"
            },
            trigger: {
              hy: "Կասկածելի խաղադրույքներ կամ ավտոմատացված ստրատեգիաներ",
              en: "Suspicious betting patterns or automated strategies"
            },
            risk: "High"
          },
          {
            name: "Slots / RTP Abuse",
            desc: {
              hy: "Սլոթերի մեխանիկայի կամ բոնուսային փուլերի կուտակման չարաշահում",
              en: "Abuse of slot game mechanics or bonus round feature hoarding"
            },
            trigger: {
              hy: "Բոնուսային ռաունդների կուտակում և չարաշահում",
              en: "Bonus round accumulation and RTP manipulation"
            },
            risk: "Medium"
          },
          {
            name: "P2P Collusion",
            desc: {
              hy: "Խաղացողների միջև միտումնավոր պարտություններ և միջոցների փոխանցում P2P խաղերում",
              en: "Intentional chip dumping and coordinated play between users in P2P games"
            },
            trigger: {
              hy: "Նարդի, Բլոտ, Պոկեր և այլ P2P խաղերում համաձայնեցված խաղ",
              en: "Coordinated play in Backgammon, Blot, Poker, and other P2P games"
            },
            risk: "Critical"
          },
          {
            name: "Bonus Fraud",
            desc: {
              hy: "Բոնուսների չարաշահում (ներառյալ P2P-ի միջոցով բոնուսի լվացում և bonus hunting)",
              en: "Bonus abuse (including bonus laundering via P2P and systematic bonus hunting)"
            },
            trigger: {
              hy: "Բոնուսային պայմանների միտումնավոր շրջանցում (ավտոմատ Blocked)",
              en: "Intentional circumvention of bonus terms (automatic Blocked status)"
            },
            risk: "Critical"
          },
          {
            name: "Game Bug / Exploit",
            desc: {
              hy: "Խաղային պրովայդերի տեխնիկական սխալի (bug) միտումնավոր օգտագործում շահույթի համար",
              en: "Intentional exploitation of a game provider technical bug or glitch for profit"
            },
            trigger: {
              hy: "Տեխնիկական խոցելիության շահագործում",
              en: "Exploitation of technical game vulnerability"
            },
            risk: "Critical"
          },
          {
            name: "Opposite Betting",
            desc: {
              hy: "Հակառակ խաղադրույքներ (օր.՝ Կարմիր/Սև) շրջանառություն ապահովելու նպատակով",
              en: "Opposite/hedged bets (e.g., Red/Black) placed solely to generate wagering turnover"
            },
            trigger: {
              hy: "Առանց իրական ռիսկի խաղադրույքներ (Turnover abuse)",
              en: "Zero-risk wagering turnover abuse"
            },
            risk: "High"
          },
          {
            name: "Provider / Game Blocked",
            desc: {
              hy: "Սահմանափակվել է միայն կոնկրետ խաղային պրովայդերի կամ խաղի (օր.՝ P2P, Skill games) հասանելիությունը",
              en: "Access restricted solely to a specific game provider or category (e.g., P2P, Skill games)"
            },
            trigger: {
              hy: "Մասնակի սահմանափակում՝ միայն կոնկրետ խաղի/պրովայդերի մասով",
              en: "Partial restriction applied only to a specific provider or game"
            },
            risk: "Warning"
          },
          {
            name: "Blacklist",
            desc: {
              hy: "Հաճախորդը բացառվում է CRM թիրախավորումներից, ակցիաներից և մարքեթինգային առաջարկներից (հաշիվը մնում է Active)",
              en: "Customer is excluded from CRM targeting, promotions, and marketing offers (account remains Active)"
            },
            trigger: {
              hy: "CRM թիրախներից և ակցիաներից բացառում (CRM & Promo Exclusion)",
              en: "Exclusion from CRM campaigns and promotional targeting (CRM-provided lists only)"
            },
            risk: "Medium"
          },
          {
            name: "Under Investigation by CR",
            desc: {
              hy: "Հաշիվը գտնվում է Casino Risk բաժնի ընթացիկ ուսումնասիրության և վերահսկողության փուլում",
              en: "Account is currently under active review and monitoring by the Casino Risk team"
            },
            trigger: {
              hy: "Ակտիվ խաղային վերլուծություն՝ մինչև վերջնական որոշում",
              en: "Active gameplay investigation pending final risk decision"
            },
            risk: "Tool/Process"
          }
        ]
      },
      {
        id: "cat-2",
        name: "BLOCKED BY IDENTITY ISSUE",
        subtitle: {
          hy: "Ինքնության և փաստաթղթերի խախտումներով արգելափակում (ներառյալ անչափահասների դեպքերը)",
          en: "Account blocking due to identity, document fraud, or underage violations"
        },
        theme: "cat-crimson",
        tags: [
          {
            name: "Account Used by Another Person",
            desc: {
              hy: "Հաշվից փաստացի օգտվում է երրորդ անձ (3rd party usage)",
              en: "Account is actively operated by a third party rather than the registered owner"
            },
            trigger: {
              hy: "Զանգով կամ տեխնիկական տվյալներով հաստատված այլ անձի օգտագործում",
              en: "3rd party usage confirmed via verification call or technical signals"
            },
            risk: "Critical"
          },
          {
            name: "Photoshop / AI",
            desc: {
              hy: "Գրաֆիկական խմբագրիչով կեղծված (Photoshop) կամ AI գեներացված փաստաթուղթ / Deepfake սելֆի",
              en: "Digitally altered (Photoshop) or AI-generated ID document / Deepfake selfie"
            },
            trigger: {
              hy: "Կեղծված փաստաթուղթ կամ AI գեներացված ID/սելֆի",
              en: "Forged document or AI-generated ID/selfie detected"
            },
            risk: "Critical"
          },
          {
            name: "Data Inconsistency",
            desc: {
              hy: "Անձնական տվյալների անհամապատասխանություն կամ դուպլիկատ հաշվում կեղծ տվյալներ",
              en: "Mismatch in personal registration details or false data across duplicate accounts"
            },
            trigger: {
              hy: "Անուն/ազգանուն, ծննդյան թիվ կամ փաստաթղթի տվյալների տարբերություն",
              en: "Discrepancy in full name, date of birth, or ID document details"
            },
            risk: "High"
          },
          {
            name: "Fake User / Duplicate CNP",
            desc: {
              hy: "Գրանցում կեղծ տվյալներով կամ արդեն օգտագործվող CNP-ով",
              en: "Registration using fabricated details or an already registered personal ID number (CNP)"
            },
            trigger: {
              hy: "Նույն անձնական համարով (CNP) կրկնակի գրանցման փորձ (Deleted)",
              en: "Duplicate registration attempt with an existing CNP (Deleted status)"
            },
            risk: "Critical"
          },
          {
            name: "Underage (<18) / Minor Involved",
            desc: {
              hy: "18-ը չլրացած անձի գրանցում կամ անչափահասի քարտի/փաստաթղթի ներգրավում",
              en: "Registration by a minor (<18) or involvement of a minor's payment card/ID"
            },
            trigger: {
              hy: "Անչափահասի մասնակցություն (Պարտադիր Blocked, ոչ Deleted)",
              en: "Minor involvement confirmed (Mandatory Blocked status, never Deleted)"
            },
            risk: "Critical"
          }
        ]
      },
      {
        id: "cat-3",
        name: "UNDER INVESTIGATION FOR VERIFICATION",
        subtitle: {
          hy: "Վերիֆիկացիայի փուլում գտնվող հաշիվներ և ստուգման մեթոդներ",
          en: "Accounts pending identity verification and standardized verification methods"
        },
        theme: "cat-emerald",
        tags: [
          {
            name: "Verification Needed",
            desc: {
              hy: "Պահանջվում է լրացուցիչ նույնականացում և վերիֆիկացիա հետևյալ տարբերակներից մեկով՝ KYCAID Static Link, Verification via Call, Selfie with Current Date, Potential VIP client without KYCaid verification, Additional Verification Requested",
              en: "Additional identity verification required via one of the standardized methods: KYCAID Static Link, Verification via Call, Selfie with Current Date, Potential VIP client without KYCaid verification, or Additional Verification Requested"
            },
            trigger: {
              hy: "Վերիֆիկացիայի գործընթաց (ենթատեսակի ընտրությամբ)",
              en: "Verification workflow triggered (with mandatory sub-type selection)"
            },
            risk: "Tool/Process",
            subtypes: VERIFICATION_SUBTYPES
          }
        ]
      },
      {
        id: "cat-4",
        name: "MULTI ACCOUNT",
        subtitle: {
          hy: "Կրկնակի հաշիվներ, նույն սարք և կապակցված խմբեր",
          en: "Duplicate accounts, shared devices, and linked syndicate networks"
        },
        theme: "cat-purple",
        tags: [
          {
            name: "Duplicate Account",
            desc: {
              hy: "Նույն անձի կողմից բացված կրկնակի հաշիվ",
              en: "Secondary or multiple accounts created and owned by the same individual"
            },
            trigger: {
              hy: "Մեկ անձի անունով երկրորդ կամ ավելի հաշիվների առկայություն",
              en: "Multiple accounts registered under the same person"
            },
            risk: "High"
          },
          {
            name: "Same Device",
            desc: {
              hy: "Միևնույն սարքից (Device) մուտք գործած տարբեր հաշիվներ",
              en: "Multiple distinct accounts accessed from the exact same physical device"
            },
            trigger: {
              hy: "Նույն Device ID / Fingerprint համընկնում տարբեր հաշիվներում",
              en: "Matching Device ID / Fingerprint detected across different accounts"
            },
            risk: "Medium"
          },
          {
            name: "Syndicate / Linked Group",
            desc: {
              hy: "Համակարգված գործող կապակցված հաշիվների խումբ (Active մոնիթորինգի տակ)",
              en: "Coordinated network of linked accounts operating together (under Active monitoring)"
            },
            trigger: {
              hy: "Խմբային սխեմաներ (P2P, բոնուս հանթինգ և այլն)",
              en: "Organized group schemes (P2P collusion, bonus hunting, etc.)"
            },
            risk: "High"
          }
        ]
      }
    ];

    const SOP_SCENARIOS = [
      {
        title: "KYC Verification Needed",
        sub: {
          hy: "Ստանդարտ վերիֆիկացիայի հարցում (KYCAID Static Link / Call / Selfie)",
          en: "Standard KYC verification request (KYCAID Static Link / Call / Selfie)"
        },
        state: "Blocked For Transactions",
        reason: "Identity Verification Issue",
        tags: ["Verification Needed"],
        subtype: "KYCAID Static Link",
        ref: "TG-258940"
      },
      {
        title: "Live / Fast Games Anomaly",
        sub: {
          hy: "Անոմալ վարքագիծ Live Casino կամ Fast/Crash խաղերում",
          en: "Anomalous betting behavior in Live Casino or Fast/Crash games"
        },
        state: "Active",
        reason: "—",
        tags: ["Live Casino Risk", "Fast Games / Crash Risk", "Under Investigation by CR"],
        ref: "TG-304912"
      },
      {
        title: "3rd Party Account Usage",
        sub: {
          hy: "Հաստատված այլ անձի կողմից հաշվի օգտագործում",
          en: "Confirmed account operation by a third party"
        },
        state: "Blocked",
        reason: "Identity Verification Issue",
        tags: ["Account Used by Another Person"],
        ref: "TG-281104"
      },
      {
        title: "Photoshop / AI Document Fraud",
        sub: {
          hy: "Կեղծված կամ AI գեներացված փաստաթղթի ներկայացում",
          en: "Submission of forged or AI-generated identity documents"
        },
        state: "Blocked",
        reason: "Identity Verification Issue",
        tags: ["Photoshop / AI"],
        ref: "Linked IDs: 546948, 546923"
      },
      {
        title: "P2P Collusion & Linked Group",
        sub: {
          hy: "P2P միտումնավոր պարտություն կամ պրովայդերի սահմանափակում",
          en: "Intentional P2P chip dumping or game provider restriction"
        },
        state: "Active",
        reason: "—",
        tags: ["P2P Collusion", "Syndicate / Linked Group", "Provider / Game Blocked"],
        ref: "Partner IDs: 243871, 244421"
      },
      {
        title: "Bonus Fraud (Confirmed Abuse)",
        sub: {
          hy: "Բոնուսային պայմանների չարաշահում կամ լվացում",
          en: "Confirmed abuse or laundering of promotional bonuses"
        },
        state: "Blocked",
        reason: "Fraud or Suspicious Activity",
        tags: ["Bonus Fraud"],
        ref: "Linked IDs: 375414, 615589"
      },
      {
        title: "Underage Gambling (<18)",
        sub: {
          hy: "Անչափահասի գրանցում կամ անչափահասի քարտի օգտագործում",
          en: "Underage registration or use of a minor's payment card"
        },
        state: "Blocked",
        reason: "Underage Gambling",
        tags: ["Underage (<18) / Minor Involved"],
        ref: "TG-290411"
      },
      {
        title: "Fake User / Duplicate CNP",
        sub: {
          hy: "Արդեն օգտագործվող CNP-ով կեղծ գրանցման հայտ",
          en: "Fraudulent registration using an already existing CNP"
        },
        state: "Deleted",
        reason: "Violation of terms and conditions",
        tags: ["Fake User / Duplicate CNP", "Duplicate Account"],
        ref: "Existing CNP ID: 412098"
      },
      {
        title: "CRM & Promo Exclusion (Blacklist)",
        sub: {
          hy: "Հաճախորդի բացառում CRM թիրախներից և ակցիաներից",
          en: "Customer exclusion from CRM targeting and promotional campaigns"
        },
        state: "Active",
        reason: "—",
        tags: ["Blacklist"],
        ref: "TG-410293"
      },
      {
        title: "Potential VIP Client (No KYCAID)",
        sub: {
          hy: "Պոտենցիալ VIP հաճախորդ՝ առանց KYCAID ստուգման",
          en: "Potential VIP player flagged prior to KYCAID verification"
        },
        state: "Active",
        reason: "—",
        tags: ["Verification Needed"],
        subtype: "Potential VIP client without KYCaid verification",
        ref: "VIP-TG-7741"
      }
    ];

    let currentLang = "hy";
    let activeRiskFilter = "ALL";
    let collapsedCats = {};
    let selectedTags = new Set(["Verification Needed"]);
    let selectedVerificationSubtype = "KYCAID Static Link";
    let activePresetIdx = 0;

    function setLanguage(lang) {
      currentLang = lang;
      document.documentElement.lang = lang;
      document.getElementById("lang-hy").classList.toggle("active", lang === "hy");
      document.getElementById("lang-en").classList.toggle("active", lang === "en");

      const t = I18N[lang];
      document.getElementById("headerSubtitle").textContent = t.headerSubtitle;
      document.getElementById("exportBtnText").textContent = t.exportBtn;

      document.getElementById("kpiCard1").title = t.kpi1Title;
      document.getElementById("kpiLabel1").textContent = t.kpi1Label;
      document.getElementById("kpiValue1").textContent = t.kpi1Value;
      document.getElementById("kpiSub1").textContent = t.kpi1Sub;

      document.getElementById("kpiCard2").title = t.kpi2Title;
      document.getElementById("kpiLabel2").textContent = t.kpi2Label;
      document.getElementById("kpiValue2").textContent = t.kpi2Value;
      document.getElementById("kpiSub2").textContent = t.kpi2Sub;

      document.getElementById("kpiCard3").title = t.kpi3Title;
      document.getElementById("kpiLabel3").textContent = t.kpi3Label;
      document.getElementById("kpiValue3").textContent = t.kpi3Value;
      document.getElementById("kpiSub3").textContent = t.kpi3Sub;

      document.getElementById("kpiCard4").title = t.kpi4Title;
      document.getElementById("kpiLabel4").textContent = t.kpi4Label;
      document.getElementById("kpiValue4").textContent = t.kpi4Value;
      document.getElementById("kpiSub4").textContent = t.kpi4Sub;

      document.getElementById("tabTextTaxonomy").textContent = t.tabTaxonomy;
      document.getElementById("tabTextSimulator").textContent = t.tabSimulator;
      document.getElementById("tabTextMatrix").textContent = t.tabMatrix;

      document.getElementById("taxonomySearch").placeholder = t.taxonomySearchPlaceholder;
      document.getElementById("riskFilterLabel").textContent = t.riskFilterLabel;
      document.getElementById("filterAllBtn").textContent = t.filterAll;
      document.getElementById("expandAllBtn").textContent = t.expandAll;
      document.getElementById("collapseAllBtn").textContent = t.collapseAll;

      document.getElementById("simPresetsTitle").textContent = t.simPresetsTitle;
      document.getElementById("resetBtn").textContent = t.resetBtn;
      document.getElementById("simSelectTagsTitle").textContent = t.simSelectTagsTitle;
      document.getElementById("engineTitle").textContent = t.engineTitle;
      document.getElementById("engineStateLabel").textContent = t.engineStateLabel;
      document.getElementById("engineReasonLabel").textContent = t.engineReasonLabel;
      document.getElementById("engineSelectedLabel").textContent = t.engineSelectedLabel;
      document.getElementById("refInput").placeholder = t.refPlaceholder;
      document.getElementById("engineNoteLabel").textContent = t.engineNoteLabel;
      document.getElementById("copyBtn").textContent = t.copyBtn;

      document.getElementById("matrixSearch").placeholder = t.matrixSearchPlaceholder;
      document.getElementById("thScenario").textContent = t.thScenario;
      document.getElementById("thTags").textContent = t.thTags;
      document.getElementById("thRef").textContent = t.thRef;

      renderTaxonomy();
      renderSimulator();
      renderMatrix();
    }

    function switchTab(tabName) {
      document.querySelectorAll(".tab-btn").forEach(btn => btn.classList.remove("active"));
      document.querySelectorAll(".tab-panel").forEach(panel => panel.classList.remove("active"));
      document.getElementById("tab-btn-" + tabName).classList.add("active");
      document.getElementById("panel-" + tabName).classList.add("active");
    }

    function goToCategoriesCollapsed() {
      switchTab("taxonomy");
      toggleAllCategories(true);
    }

    function goToTagsExpanded() {
      switchTab("taxonomy");
      toggleAllCategories(false);
    }

    function toggleAllCategories(collapse) {
      CATEGORIES.forEach(c => {
        collapsedCats[c.id] = collapse;
      });
      renderTaxonomy();
    }

    function toggleSingleCategory(catId) {
      collapsedCats[catId] = !collapsedCats[catId];
      renderTaxonomy();
    }

    function setRiskFilter(risk, btnEl) {
      activeRiskFilter = risk;
      document.querySelectorAll(".filter-controls .pill-btn").forEach(b => {
        if (!b.parentElement.classList.contains("accordion-actions")) {
          b.classList.remove("active");
        }
      });
      btnEl.classList.add("active");
      renderTaxonomy();
    }

    function getRiskBadgeClass(risk) {
      if (risk === "Critical") return "risk-critical";
      if (risk === "High") return "risk-high";
      if (risk === "Medium") return "risk-medium";
      if (risk === "Warning") return "risk-warning";
      return "risk-process";
    }

    function renderTaxonomy() {
      const q = document.getElementById("taxonomySearch").value.trim().toLowerCase();
      const container = document.getElementById("taxonomyContainer");
      const t = I18N[currentLang];
      container.innerHTML = "";

      CATEGORIES.forEach(cat => {
        const filteredTags = cat.tags.filter(tag => {
          const matchesRisk = activeRiskFilter === "ALL" || tag.risk === activeRiskFilter;
          const matchesSub = tag.subtypes && tag.subtypes.some(s => s.toLowerCase().includes(q));
          const matchesQuery = !q ||
            tag.name.toLowerCase().includes(q) ||
            tag.desc.hy.toLowerCase().includes(q) ||
            tag.desc.en.toLowerCase().includes(q) ||
            tag.trigger.hy.toLowerCase().includes(q) ||
            tag.trigger.en.toLowerCase().includes(q) ||
            cat.name.toLowerCase().includes(q) ||
            matchesSub;
          return matchesRisk && matchesQuery;
        });

        if (filteredTags.length === 0) return;

        const isCollapsed = !!collapsedCats[cat.id] && !q;
        const card = document.createElement("div");
        card.className = `category-card ${cat.theme} ${isCollapsed ? "collapsed" : ""}`;

        const tagsHtml = filteredTags.map(tag => {
          const subHtml = tag.subtypes ? `
            <div class="sub-methods-list">
              ${tag.subtypes.map(s => `<span class="sub-method-pill">${s}</span>`).join("")}
            </div>
          ` : "";

          return `
            <div class="tag-item">
              <div class="tag-main">
                <div class="tag-title-row">
                  <span class="tag-label-badge">${t.tagBadge}</span>
                  <span class="tag-name">${tag.name}</span>
                </div>
                <div class="tag-desc">${tag.desc[currentLang]}</div>
                ${subHtml}
                <div class="tag-trigger"><strong>Trigger:</strong> ${tag.trigger[currentLang]}</div>
              </div>
              <div class="tag-meta-right">
                <span class="risk-badge ${getRiskBadgeClass(tag.risk)}">${tag.risk}</span>
                <button type="button" class="sim-shortcut" onclick="testTagInSimulator('${tag.name.replace(/'/g, "\\'")}')">${t.simShortcut}</button>
              </div>
            </div>
          `;
        }).join("");

        card.innerHTML = `
          <div class="category-header" onclick="toggleSingleCategory('${cat.id}')">
            <div class="cat-title-wrap">
              <div class="cat-badge-row">
                <span class="cat-badge">${t.catBadge}</span>
                <h2>${cat.name}</h2>
              </div>
              <p>${cat.subtitle[currentLang]}</p>
            </div>
            <div class="cat-right">
              <span class="tag-count-pill">${filteredTags.length} ${t.tagCountSuffix}</span>
              <div class="chevron-btn">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                  <polyline points="6 9 12 15 18 9"/>
                </svg>
              </div>
            </div>
          </div>
          <div class="category-body">
            ${tagsHtml}
          </div>
        `;
        container.appendChild(card);
      });
    }

    function testTagInSimulator(tagName) {
      selectedTags.clear();
      selectedTags.add(tagName);
      activePresetIdx = null;
      switchTab("simulator");
      renderSimulator();
    }

    function applyPreset(idx) {
      const preset = SOP_SCENARIOS[idx];
      selectedTags = new Set(preset.tags);
      if (preset.subtype) {
        selectedVerificationSubtype = preset.subtype;
      }
      activePresetIdx = idx;
      document.getElementById("refInput").value = preset.ref;
      renderSimulator();
    }

    function toggleSimTag(tagName) {
      if (selectedTags.has(tagName)) {
        selectedTags.delete(tagName);
      } else {
        selectedTags.add(tagName);
      }
      activePresetIdx = null;
      renderSimulator();
    }

    function changeVerificationSubtype(val) {
      selectedVerificationSubtype = val;
      activePresetIdx = null;
      updateEngine();
    }

    function resetSimulator() {
      selectedTags.clear();
      activePresetIdx = null;
      document.getElementById("refInput").value = "";
      renderSimulator();
    }

    function evaluateRules(tagsArr) {
      const has = (name) => tagsArr.includes(name);

      if (tagsArr.length === 0) {
        return { state: "Active", reason: "—" };
      }

      if (has("Fake User / Duplicate CNP")) {
        return { state: "Deleted", reason: "Violation of terms and conditions" };
      }

      if (has("Underage (<18) / Minor Involved")) {
        return { state: "Blocked", reason: "Underage Gambling" };
      }

      if (
        has("Account Used by Another Person") ||
        has("Photoshop / AI") ||
        has("Data Inconsistency")
      ) {
        return { state: "Blocked", reason: "Identity Verification Issue" };
      }

      if (has("Duplicate Account")) {
        return { state: "Blocked", reason: "Multiple Account" };
      }

      if (has("Bonus Fraud") || has("Game Bug / Exploit")) {
        return { state: "Blocked", reason: "Fraud or Suspicious Activity" };
      }

      if (has("Verification Needed")) {
        if (selectedVerificationSubtype === "Potential VIP client without KYCaid verification") {
          return { state: "Active", reason: "—" };
        }
        return { state: "Blocked For Transactions", reason: "Identity Verification Issue" };
      }

      return { state: "Active", reason: "—" };
    }

    function getStatePillClass(state) {
      if (state === "Deleted") return "state-deleted";
      if (state === "Blocked") return "state-blocked";
      if (state === "Blocked For Transactions") return "state-tx-block";
      return "state-active";
    }

    function renderSimulator() {
      const t = I18N[currentLang];
      const presetsEl = document.getElementById("presetsContainer");
      presetsEl.innerHTML = SOP_SCENARIOS.map((sc, idx) => `
        <button class="preset-btn ${activePresetIdx === idx ? "active" : ""}" onclick="applyPreset(${idx})">
          <span>${sc.title}</span>
          ${activePresetIdx === idx ? `<span class="preset-active-tag">${t.activePresetBadge}</span>` : ""}
        </button>
      `).join("");

      const tagsEl = document.getElementById("simulatorTagsContainer");
      tagsEl.innerHTML = CATEGORIES.map(cat => {
        const countInCat = cat.tags.filter(tag => selectedTags.has(tag.name)).length;
        const chipsHtml = cat.tags.map(tag => {
          const isSel = selectedTags.has(tag.name);
          return `
            <button class="tag-chip ${isSel ? "selected" : ""}" onclick="toggleSimTag('${tag.name.replace(/'/g, "\\'")}')">
              ${isSel ? "✓ " : ""}${tag.name}
            </button>
          `;
        }).join("");

        let subtypeHtml = "";
        if (cat.id === "cat-3" && selectedTags.has("Verification Needed")) {
          subtypeHtml = `
            <div class="sub-select-box">
              <label class="sub-select-label">${t.subSelectLabel}</label>
              <select class="sub-select" onchange="changeVerificationSubtype(this.value)">
                ${VERIFICATION_SUBTYPES.map(st => `<option value="${st}" ${selectedVerificationSubtype === st ? "selected" : ""}>${st}</option>`).join("")}
              </select>
            </div>
          `;
        }

        return `
          <div class="sim-cat-group">
            <div class="sim-cat-title">
              <span>${cat.name}</span>
              <span>${countInCat > 0 ? countInCat + " " + t.selectedSuffix : ""}</span>
            </div>
            <div class="chips-wrap">${chipsHtml}</div>
            ${subtypeHtml}
          </div>
        `;
      }).join("");

      updateEngine();
    }

    function updateEngine() {
      const t = I18N[currentLang];
      const tagsArr = Array.from(selectedTags);
      const decision = evaluateRules(tagsArr);
      const refVal = document.getElementById("refInput").value.trim() || "N/A";

      document.getElementById("engineState").innerHTML = `
        <span class="state-pill ${getStatePillClass(decision.state)}">${decision.state}</span>
      `;
      document.getElementById("engineReason").textContent = decision.reason;
      document.getElementById("selectedCount").textContent = tagsArr.length;

      const displayTags = tagsArr.map(tag =>
        tag === "Verification Needed" ? `Verification Needed (${selectedVerificationSubtype})` : tag
      );

      const selContainer = document.getElementById("engineSelectedTags");
      if (displayTags.length === 0) {
        selContainer.innerHTML = `<span style="color: var(--text-muted); font-size: 12px;">${t.noTagSelected}</span>`;
      } else {
        selContainer.innerHTML = displayTags.map(tag => `<span class="matrix-tag-badge">${tag}</span>`).join("");
      }

      const tagsFormatted = displayTags.length > 0 ? displayTags.map(tag => `[${tag}]`).join(" + ") : "[None]";
      const crmText = `State: ${decision.state}\nReason: ${decision.reason}\nTags: ${tagsFormatted}\nReference: ${refVal}`;
      document.getElementById("crmOutput").textContent = crmText;
    }

    function copyCrmNote() {
      const t = I18N[currentLang];
      const text = document.getElementById("crmOutput").textContent;
      navigator.clipboard.writeText(text).then(() => {
        const btn = document.getElementById("copyBtn");
        btn.textContent = t.copiedBtn;
        setTimeout(() => { btn.textContent = I18N[currentLang].copyBtn; }, 1600);
      });
    }

    function renderMatrix() {
      const q = document.getElementById("matrixSearch").value.trim().toLowerCase();
      const tbody = document.getElementById("matrixBody");
      tbody.innerHTML = "";

      SOP_SCENARIOS.forEach((sc, idx) => {
        const match = !q ||
          sc.title.toLowerCase().includes(q) ||
          sc.sub.hy.toLowerCase().includes(q) ||
          sc.sub.en.toLowerCase().includes(q) ||
          sc.state.toLowerCase().includes(q) ||
          sc.reason.toLowerCase().includes(q) ||
          sc.tags.some(tag => tag.toLowerCase().includes(q)) ||
          (sc.subtype && sc.subtype.toLowerCase().includes(q));

        if (!match) return;

        const tagsHtml = sc.tags.map(tag => {
          const label = (tag === "Verification Needed" && sc.subtype) ? `${tag} (${sc.subtype})` : tag;
          return `<span class="matrix-tag-badge">${label}</span>`;
        }).join("");

        const tr = document.createElement("tr");
        tr.innerHTML = `
          <td class="row-num">${idx + 1}</td>
          <td>
            <div class="sop-title">${sc.title}</div>
            <div class="sop-sub">${sc.sub[currentLang]}</div>
          </td>
          <td><span class="state-pill ${getStatePillClass(sc.state)}" style="font-size: 12px; padding: 4px 10px;">${sc.state}</span></td>
          <td style="font-weight: 600; color: #E2E8F0;">${sc.reason}</td>
          <td>${tagsHtml}</td>
          <td><span class="ref-code">${sc.ref}</span></td>
        `;
        tbody.appendChild(tr);
      });
    }

    // Initialize
    renderTaxonomy();
    renderSimulator();
    renderMatrix();
  </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Generated bilingual index.html successfully. Length:", len(html_content))