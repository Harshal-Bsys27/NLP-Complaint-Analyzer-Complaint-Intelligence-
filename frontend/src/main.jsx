import React, { useEffect, useState } from 'react';
import { createRoot } from 'react-dom/client';
import { Activity, ArrowUpRight, BarChart3, CheckCircle2, ClipboardCheck, ClipboardList, Copy, FileText, Gauge, LoaderCircle, Maximize2, MessageSquareText, Minimize2, Moon, Network, PanelLeftClose, PanelLeftOpen, ShieldCheck, Sparkles, Sun, Target, ThumbsDown, ThumbsUp, TrendingUp, TriangleAlert } from 'lucide-react';
import { Bar, BarChart, CartesianGrid, Cell, Pie, PieChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';
import './styles.css';
import './themes.css';
import './readability.css';
import './palette.css';

const API = import.meta.env.VITE_API_URL || 'http://localhost:8000';
const samples = {
  'Credit reporting': 'The credit report contains incorrect information and my dispute was not fixed.',
  'Debt collection': 'A debt collector keeps contacting me about a debt that I already paid.',
  Mortgage: 'My mortgage payment was recorded incorrectly and I need help correcting it.',
};

function App() {
  const [page, setPage] = useState('analyzer');
  const [theme, setTheme] = useState(() => localStorage.getItem('complaint-intelligence-theme') === 'light' ? 'light' : 'dark');
  const [text, setText] = useState('');
  const [sample, setSample] = useState('');
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const [dashboard, setDashboard] = useState(null);
  const [health, setHealth] = useState(null);
  const [isFullscreen, setIsFullscreen] = useState(false);
  const [sidebarCollapsed, setSidebarCollapsed] = useState(false);
  const [cases, setCases] = useState([]);

  useEffect(() => {
    document.documentElement.dataset.theme = theme;
    localStorage.setItem('complaint-intelligence-theme', theme);
  }, [theme]);

  useEffect(() => {
    fetch(`${API}/api/health`).then((response) => response.json()).then(setHealth).catch(() => setHealth({ status: 'offline', model_ready: false }));
  }, []);

  useEffect(() => {
    if (page === 'analytics') fetch(`${API}/api/dashboard`).then((response) => response.json()).then(setDashboard).catch(() => setDashboard(null));
    if (page === 'tracker') fetch(`${API}/api/cases`).then((response) => response.json()).then((payload) => setCases(payload.cases || [])).catch(() => setCases([]));
  }, [page]);

  useEffect(() => {
    const handleFullscreenChange = () => setIsFullscreen(Boolean(document.fullscreenElement));
    document.addEventListener('fullscreenchange', handleFullscreenChange);
    return () => document.removeEventListener('fullscreenchange', handleFullscreenChange);
  }, []);

  const toggleFullscreen = async () => {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else await document.documentElement.requestFullscreen();
    } catch (fullscreenError) {
      setError(`Fullscreen mode is unavailable: ${fullscreenError.message}`);
    }
  };

  const analyze = async () => {
    setError('');
    if (text.trim().length < 5) return setError('Enter at least five characters so the language model has enough context.');
    setBusy(true);
    try {
      const response = await fetch(`${API}/api/analyze`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ text }) });
      const payload = await response.json();
      if (!response.ok) throw new Error(payload.detail || 'Analysis failed.');
      setResult(payload);
      setHistory((current) => [{ text, ...payload, time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) }, ...current].slice(0, 8));
    } catch (requestError) { setError(requestError.message); }
    finally { setBusy(false); }
  };

  const selectSample = (value) => { setSample(value); setText(samples[value] || ''); };

  return <div className={sidebarCollapsed ? 'app-shell sidebar-collapsed' : 'app-shell'}>
    <aside className="sidebar" aria-hidden={sidebarCollapsed} inert={sidebarCollapsed}>
      <div className="brand"><div className="brand-mark">CI</div><div><strong>Complaint</strong><strong className="brand-accent">Intelligence</strong><small>Resolution workspace</small></div></div>
      <div className="side-label">Workspace</div>
      <button className={page === 'analyzer' ? 'nav-item active' : 'nav-item'} onClick={() => setPage('analyzer')}><MessageSquareText size={17}/> Analyzer <span>01</span></button>
      <button className={page === 'analytics' ? 'nav-item active' : 'nav-item'} onClick={() => setPage('analytics')}><BarChart3 size={17}/> Analytics <span>02</span></button>
      <button className={page === 'tracker' ? 'nav-item active' : 'nav-item'} onClick={() => setPage('tracker')}><ClipboardList size={17}/> Case tracker <span>03</span></button>
      <div className="side-footer"><div className="side-label">System</div><div className="system-state"><span className={health?.status === 'ok' ? 'pulse online' : 'pulse'}></span>{health?.model_ready ? 'Model online' : 'Model unavailable'}</div><p>Classical NLP triage powered by TF-IDF and Linear SVM.</p></div>
    </aside>
    <main className="main-content">
      <header className="topbar">
        <button className="sidebar-toggle" onClick={() => setSidebarCollapsed((collapsed) => !collapsed)} aria-label={sidebarCollapsed ? 'Expand sidebar' : 'Collapse sidebar'} aria-expanded={!sidebarCollapsed} title={sidebarCollapsed ? 'Expand sidebar' : 'Collapse sidebar'}>{sidebarCollapsed ? <PanelLeftOpen size={18}/> : <PanelLeftClose size={18}/>}</button>
        <div className="topbar-brand"><div className="topbar-mark">CI</div><div><div className="topbar-product">Complaint <em>Intelligence</em></div><div className="topbar-subtitle">NLP resolution workspace <span>/</span> {page === 'analyzer' ? 'Analyzer' : page === 'analytics' ? 'Analytics' : 'Case tracker'}</div></div></div>
        <nav className="top-nav-links"><button className={page === 'analyzer' ? 'selected' : ''} onClick={() => setPage('analyzer')}><MessageSquareText size={14}/> Analyze</button><button className={page === 'analytics' ? 'selected' : ''} onClick={() => setPage('analytics')}><BarChart3 size={14}/> Analytics</button><button className={page === 'tracker' ? 'selected' : ''} onClick={() => setPage('tracker')}><ClipboardList size={14}/> Cases</button></nav>
        <div className="top-actions">
          <div className="top-meta"><span className="status-pill"><span className="live-dot"></span> System online</span><span className="avatar">CI</span></div>
          <button className="theme-toggle" onClick={() => setTheme((current) => current === 'dark' ? 'light' : 'dark')} aria-label={`Switch to ${theme === 'dark' ? 'light' : 'dark'} theme`} aria-pressed={theme === 'light'} title={`Switch to ${theme === 'dark' ? 'light' : 'dark'} theme`}>{theme === 'dark' ? <Sun size={17}/> : <Moon size={17}/>}</button>
          <button className="fullscreen-button" onClick={toggleFullscreen} aria-label={isFullscreen ? 'Exit fullscreen' : 'Enter fullscreen'} title={isFullscreen ? 'Exit fullscreen' : 'Enter fullscreen'}>{isFullscreen ? <Minimize2 size={16}/> : <Maximize2 size={16}/>}<span>{isFullscreen ? 'Exit' : 'Fullscreen'}</span></button>
        </div>
      </header>
      {page === 'analyzer' ? <Analyzer text={text} setText={setText} sample={sample} selectSample={selectSample} result={result} history={history} busy={busy} error={error} analyze={analyze}/> : page === 'analytics' ? <Analytics dashboard={dashboard}/> : <CaseTracker cases={cases} refreshCases={() => fetch(`${API}/api/cases`).then((response) => response.json()).then((payload) => setCases(payload.cases || []))}/>} 
    </main>
  </div>;
}

function Analyzer({ text, setText, sample, selectSample, result, history, busy, error, analyze }) {
  return <section className="content-wrap">
    <div className="section-intro"><div className="overline">NLP operations / 01</div><h1>Turn complaint language into a clear next step.</h1><p>Classify, prioritize, and route customer complaints with an interpretable language workflow.</p></div>
    <div className="composer-grid"><div className="composer-panel"><div className="panel-heading"><div><span className="panel-index">01</span><strong>Complaint narrative</strong></div><span className="mono">INPUT</span></div><div className="sample-row"><span>Try a sample</span>{Object.keys(samples).map((name) => <button key={name} className={sample === name ? 'sample active' : 'sample'} onClick={() => selectSample(name)}>{name}</button>)}</div><textarea value={text} onChange={(event) => setText(event.target.value)} placeholder="Describe what happened in the customer's own words..." maxLength={5000}/><div className="composer-footer"><span>{text.length.toLocaleString()} / 5,000 characters</span><button className="primary-action" onClick={analyze} disabled={busy}>{busy ? <><LoaderCircle className="spin" size={16}/> Analyzing</> : <><Sparkles size={16}/> Analyze complaint</>}</button></div>{error && <div className="error"><TriangleAlert size={15}/>{error}</div>}</div><div className="method-panel"><div className="overline">How it works</div><h3>Signals, not black boxes.</h3><p>Every result combines the trained classifier with transparent NLP indicators that can be explained in a viva.</p><div className="method"><ClipboardCheck size={17}/><span><b>Clean</b>Normalize, tokenize, and lemmatize text.</span></div><div className="method"><Target size={17}/><span><b>Classify</b>TF-IDF features feed the Linear SVM.</span></div><div className="method"><ShieldCheck size={17}/><span><b>Route</b>Priority and department signals complete the triage.</span></div></div></div>
    {result && <Result result={result} complaintText={text}/>} 
    {history.length > 0 && <div className="history"><div className="section-heading"><div><div className="overline">Recent signals / 03</div><h2>Analysis history</h2></div><span className="muted">{history.length} recent analyses</span></div><div className="history-list">{history.map((item, index) => <div className="history-row" key={`${item.time}-${index}`}><span className="history-time">{item.time}</span><span className="history-text">{item.text}</span><span className="tag">{item.category}</span><span className={item.priority === 'HIGH' ? 'tag danger' : 'tag'}>{item.priority}</span></div>)}</div></div>}
  </section>;
}

function Result({ result, complaintText }) {
  const [feedbackState, setFeedbackState] = useState('');
  const [copyState, setCopyState] = useState('');
  const [caseState, setCaseState] = useState('');
  const [correctedCategory, setCorrectedCategory] = useState('');
  const [correctedPriority, setCorrectedPriority] = useState('');
  const sendFeedback = async (helpful) => {
    setFeedbackState('Saving');
    try {
      await fetch(`${API}/api/feedback`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          complaint_text: complaintText,
          predicted_category: result.category,
          corrected_category: correctedCategory || null,
          predicted_priority: result.priority,
          corrected_priority: correctedPriority || null,
          helpful,
        }),
      });
      setFeedbackState('Saved');
    } catch {
      setFeedbackState('Unavailable');
    }
  };
  const createCase = async () => {
    setCaseState('Creating');
    try {
      const response = await fetch(`${API}/api/cases`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          complaint_text: complaintText,
          category: result.category,
          sentiment: result.sentiment?.label || 'NEUTRAL',
          priority: result.priority,
          department: result.department,
          risk_score: result.risk?.score ?? 0,
          risk_level: result.risk?.level || 'UNKNOWN',
          recommendation: result.recommendation?.action || '',
        }),
      });
      const payload = await response.json();
      if (!response.ok) throw new Error(payload.detail || 'Could not create case.');
      setCaseState(`Created ${payload.case_id}`);
    } catch (error) {
      setCaseState(error.message);
    }
  };
  const copyResult = async () => {
    const summary = JSON.stringify({ complaint_text: complaintText, ...result }, null, 2);
    try {
      await navigator.clipboard.writeText(summary);
      setCopyState('Copied');
      window.setTimeout(() => setCopyState(''), 1800);
    } catch {
      setCopyState('Unavailable');
    }
  };
  return <section className="result-section"><div className="result-heading"><div><div className="overline">Signal report / fresh analysis</div><h2>Recommended resolution path</h2></div><span className="status-chip"><CheckCircle2 size={15}/> {result.model_status === 'trained_model' ? 'Trained model' : 'Model unavailable'}</span></div><div className="result-grid"><ResultCard icon={<FileText/>} label="Category" value={result.category}/><ResultCard icon={<Activity/>} label="Sentiment" value={result.sentiment.label} accent="aqua"/><ResultCard icon={<TriangleAlert/>} label="Priority" value={result.priority} accent="coral"/><ResultCard icon={<Network/>} label="Department" value={result.department}/></div><div className="detail-grid"><div className="detail-panel"><div className="panel-heading"><strong>Interpretation</strong><span className="mono">NLP SIGNALS</span></div><div className="detail-line"><span>Confidence</span><b>{result.confidence ? `${(result.confidence * 100).toFixed(2)}%` : 'Unavailable'}</b></div><div className="confidence"><span style={{ width: `${Math.min(result.confidence * 100, 100)}%` }}></span></div><div className="detail-line"><span>Important terms</span><b>{result.keywords.join(', ') || 'None detected'}</b></div><div className="detail-line"><span>Priority indicators</span><b>{result.priority_terms.join(', ') || 'None detected'}</b></div><div className="detail-line"><span>Category evidence</span><b>{result.category_terms?.join(', ') || 'Unavailable'}</b></div></div><div className="detail-panel"><div className="panel-heading"><strong>Recommended action</strong><span className="mono">NEXT STEP</span></div><p className="processed">{result.recommendation?.action || 'Review the complaint and route it to the recommended department.'}</p><div className="risk-row"><span>Risk score</span><b>{result.risk?.score ?? '--'} / 100 · {result.risk?.level || 'UNKNOWN'}</b></div></div></div><div className="feedback-panel"><div><strong>Was this analysis useful?</strong><span>Help improve future complaint triage.</span></div><div className="feedback-corrections"><select value={correctedCategory} onChange={(event) => setCorrectedCategory(event.target.value)} aria-label="Corrected complaint category"><option value="">Keep predicted category</option><option value="Credit Reporting Or Other Personal Consumer Reports">Credit reporting</option><option value="Debt collection">Debt collection</option><option value="Mortgage">Mortgage</option></select><select value={correctedPriority} onChange={(event) => setCorrectedPriority(event.target.value)} aria-label="Corrected priority"><option value="">Keep predicted priority</option><option value="LOW">Low</option><option value="MEDIUM">Medium</option><option value="HIGH">High</option></select></div><div className="feedback-actions"><button onClick={() => sendFeedback(true)} disabled={feedbackState === 'Saving'}><ThumbsUp size={14}/> Correct</button><button onClick={() => sendFeedback(false)} disabled={feedbackState === 'Saving'}><ThumbsDown size={14}/> Needs review</button><button onClick={createCase} disabled={caseState === 'Creating'}><ClipboardList size={14}/> Create case</button><button onClick={copyResult}><Copy size={14}/> Copy</button><span className="muted">{caseState || copyState || feedbackState}</span></div></div></section>;
}
function CaseTracker({ cases, refreshCases }) {
  const [statusFilter, setStatusFilter] = useState('');
  const [search, setSearch] = useState('');
  const visibleCases = cases.filter((item) => (!statusFilter || item.status === statusFilter) && (!search || JSON.stringify(item).toLowerCase().includes(search.toLowerCase())));
  const updateStatus = async (caseId, status) => {
    await fetch(`${API}/api/cases/status`, { method: 'PATCH', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ case_id: caseId, status, note: `Status changed to ${status}` }) });
    refreshCases();
  };
  const formatDate = (value) => value ? new Date(value).toLocaleString([], { dateStyle: 'medium', timeStyle: 'short' }) : '--';
  return <section className="content-wrap"><div className="section-intro"><div className="overline">Case operations / 03</div><h1>Track complaints through resolution.</h1><p>Review cases created from complaint analysis, update status, and keep a local resolution history.</p></div><div className="tracker-toolbar"><div className="filter-title"><ClipboardList size={16}/><span>Case workspace</span></div><select value={statusFilter} onChange={(event) => setStatusFilter(event.target.value)} aria-label="Filter cases by status"><option value="">All statuses</option><option>New</option><option>Under Review</option><option>Resolved</option><option>Closed</option></select><input value={search} onChange={(event) => setSearch(event.target.value)} placeholder="Search case ID or complaint" aria-label="Search tracked cases"/><button className="refresh-button" onClick={refreshCases}>Refresh</button></div><div className="tracker-summary"><Stat icon={<ClipboardList/>} label="Total cases" value={cases.length.toString()}/><Stat icon={<TriangleAlert/>} label="High priority" value={cases.filter((item) => item.priority === 'HIGH').length.toString()}/><Stat icon={<CheckCircle2/>} label="Resolved" value={cases.filter((item) => item.status === 'Resolved' || item.status === 'Closed').length.toString()}/></div><div className="case-list"><div className="panel-heading tracker-heading"><strong>{visibleCases.length} tracked cases</strong><span className="mono">LOCAL WORKSPACE</span></div>{visibleCases.length === 0 ? <div className="empty-state">No cases match the current filters. Create a case from an analysis result.</div> : visibleCases.map((item) => <article className="case-card" key={item.case_id}><div className="case-card-header"><div><span className="case-id">{item.case_id}</span><strong>{item.category}</strong></div><span className={`case-status status-${item.status.toLowerCase().replace(' ', '-')}`}>{item.status}</span></div><p className="case-copy">{item.complaint_text}</p><div className="case-meta"><span><b>Sentiment</b>{item.sentiment}</span><span><b>Priority</b>{item.priority}</span><span><b>Department</b>{item.department}</span><span><b>Risk</b>{item.risk_score}/100 · {item.risk_level}</span></div><div className="case-actions"><select value={item.status} onChange={(event) => updateStatus(item.case_id, event.target.value)} aria-label={`Update status for ${item.case_id}`}><option>New</option><option>Under Review</option><option>Resolved</option><option>Closed</option></select><span className="muted">Updated {formatDate(item.updated_at)}</span></div></article>)}</div></section>;
}

function ResultCard({ icon, label, value, accent = '' }) { return <div className={`result-card ${accent}`}><span className="card-icon">{React.cloneElement(icon, { size: 17 })}</span><span className="card-label">{label}</span><strong>{value}</strong></div>; }

function Analytics({ dashboard }) {
  const [categoryFilter, setCategoryFilter] = useState('');
  const [searchFilter, setSearchFilter] = useState('');
  const [filteredDashboard, setFilteredDashboard] = useState(dashboard);
  const [isRefreshing, setIsRefreshing] = useState(false);
  useEffect(() => { setFilteredDashboard(dashboard); }, [dashboard]);
  const loadDashboard = async (signal) => {
    setIsRefreshing(true);
    const params = new URLSearchParams();
    if (categoryFilter) params.set('category', categoryFilter);
    if (searchFilter) params.set('search', searchFilter);
    try {
      const response = await fetch(`${API}/api/dashboard?${params}`, { signal });
      if (!response.ok) throw new Error('Dashboard refresh failed.');
      setFilteredDashboard(await response.json());
    } catch (error) {
      if (error.name !== 'AbortError') console.error(error);
    } finally {
      if (!signal?.aborted) setIsRefreshing(false);
    }
  };
  useEffect(() => {
    const controller = new AbortController();
    loadDashboard(controller.signal);
    return () => controller.abort();
  }, [categoryFilter, searchFilter]);
  const activeDashboard = filteredDashboard || {};
  const comparison = activeDashboard.comparison || [];
  const evaluation = activeDashboard.evaluation;
  const overview = activeDashboard.overview || {};
  const chartData = comparison.map((item) => ({ name: item.model.replace(' Regression', ''), f1: +(item.f1 * 100).toFixed(1), accuracy: +(item.accuracy * 100).toFixed(1) }));
  const metricData = evaluation ? [{ name: 'Accuracy', value: +(evaluation.accuracy * 100).toFixed(1) }, { name: 'Precision', value: +(evaluation.precision * 100).toFixed(1) }, { name: 'Recall', value: +(evaluation.recall * 100).toFixed(1) }, { name: 'F1', value: +(evaluation.f1 * 100).toFixed(1) }] : [];
  const sentimentData = overview.sentiment || [];
  const priorityData = overview.priority || [];
  const exportData = JSON.stringify(activeDashboard, null, 2);
  const records = overview.records || [];
  const csvEscape = (value) => `"${String(value ?? '').replaceAll('"', '""')}"`;
  const csvData = [
    ['Category', 'Sentiment', 'Priority', 'Complaint'].join(','),
    ...records.map((record) => [record.category, record.sentiment, record.priority, record.complaint].map(csvEscape).join(',')),
  ].join('\n');
  const csvExport = `data:text/csv;charset=utf-8,%EF%BB%BF${encodeURIComponent(csvData)}`;
  return <section className="content-wrap"><div className="analytics-hero"><div><div className="overline">Workspace intelligence / 02</div><h1>Evidence behind every decision.</h1><p>Monitor the dataset, triage signals, and model quality from one reviewable operations surface.</p></div><div className="data-badge"><span className="live-dot"></span><b>{activeDashboard.model_ready ? 'Production model ready' : 'Model attention required'}</b><small>Current workspace</small></div></div><div className="filter-bar"><div className="filter-title"><BarChart3 size={16}/><span>Filter workspace</span></div><select value={categoryFilter} onChange={(event) => setCategoryFilter(event.target.value)} aria-label="Filter analytics by category"><option value="">All categories</option>{(overview.categories || []).map((item) => <option key={item.name} value={item.name}>{item.name}</option>)}</select><input value={searchFilter} onChange={(event) => setSearchFilter(event.target.value)} placeholder="Search complaint text" aria-label="Search complaint text"/><div className="export-actions"><a className="export-button" href={csvExport} download="complaint-dashboard.csv" aria-label="Export filtered analytics as CSV"><ArrowUpRight size={14}/> Export CSV</a><a className="export-button export-json" href={`data:application/json;charset=utf-8,${encodeURIComponent(exportData)}`} download="complaint-dashboard.json" aria-label="Export dashboard data as JSON"><ArrowUpRight size={14}/> Export JSON</a></div></div><div className="stat-grid"><Stat icon={<FileText/>} label="Complaints" value={overview.total ? overview.total.toLocaleString() : '--'}/><Stat icon={<Gauge/>} label="Accuracy" value={evaluation ? `${(evaluation.accuracy * 100).toFixed(2)}%` : '--'}/><Stat icon={<Target/>} label="Macro F1" value={evaluation ? `${(evaluation.f1 * 100).toFixed(2)}%` : '--'}/><Stat icon={<TrendingUp/>} label="Best model" value={comparison[0]?.model || '--'}/></div><div className="dashboard-section-title"><div><div className="overline">Dataset signals</div><h2>Complaint landscape</h2></div><span className="muted">Derived from current CSV</span></div><div className="signal-grid"><SignalList title="Category distribution" items={overview.categories || []} color="mint"/><SignalList title="Sentiment mix" items={sentimentData} color="aqua"/><SignalList title="Priority mix" items={priorityData} color="coral"/></div><div className="dashboard-section-title model-title"><div><div className="overline">Validation / 04</div><h2>Model evaluation</h2></div><span className="muted">Held-out test set</span></div><div className="chart-grid"><div className="chart-panel"><div className="panel-heading"><strong>Model comparison</strong><span className="mono">F1 / ACCURACY</span></div><div className="chart"><ResponsiveContainer width="100%" height={290}><BarChart data={chartData} margin={{ top: 12, right: 12, bottom: 8, left: -12 }}><CartesianGrid stroke="#24332f" vertical={false}/><XAxis dataKey="name" stroke="#81918a" fontSize={11}/><YAxis stroke="#81918a" fontSize={11} domain={[0, 100]}/><Tooltip contentStyle={{ background: '#17211f', border: '1px solid #30433d', borderRadius: 8 }} /><Bar dataKey="f1" name="Macro F1" fill="#b6f36b" radius={[4,4,0,0]}/><Bar dataKey="accuracy" name="Accuracy" fill="#85e4d1" radius={[4,4,0,0]}/></BarChart></ResponsiveContainer></div></div><div className="chart-panel"><div className="panel-heading"><strong>Evaluation profile</strong><span className="mono">CURRENT MODEL</span></div><div className="chart"><ResponsiveContainer width="100%" height={290}><PieChart><Pie data={metricData} dataKey="value" nameKey="name" cx="50%" cy="48%" innerRadius={70} outerRadius={105} paddingAngle={4}>{metricData.map((entry, index) => <Cell key={entry.name} fill={['#b6f36b','#85e4d1','#ffbf69','#ff8e73'][index]}/>)}</Pie><Tooltip contentStyle={{ background: '#17211f', border: '1px solid #30433d', borderRadius: 8 }}/></PieChart></ResponsiveContainer></div></div></div><div className="comparison-table">{comparison.map((item, index) => <div className="comparison-row" key={item.model}><span className="rank">0{index + 1}</span><b>{item.model}</b><span>Accuracy <strong>{(item.accuracy * 100).toFixed(2)}%</strong></span><span>Macro F1 <strong>{(item.f1 * 100).toFixed(2)}%</strong></span></div>)}</div>{evaluation && <div className="matrix-panel"><div className="panel-heading"><strong>Confusion matrix</strong><span className="mono">ACTUAL / PREDICTED</span></div><div className="matrix-grid">{evaluation.confusion_matrix?.map((row, rowIndex) => row.map((value, columnIndex) => <div className="matrix-cell" key={`${rowIndex}-${columnIndex}`} style={{ opacity: .35 + (value / Math.max(...evaluation.confusion_matrix.flat())) * .65 }}><b>{value}</b><small>{evaluation.labels[rowIndex]} / {evaluation.labels[columnIndex]}</small></div>))}</div></div>}<div className="evaluation-note"><ShieldCheck size={18}/><div><b>Interpretation note</b><span>Metrics are macro-averaged across the three trained complaint categories. Linear SVM is selected because it achieved the strongest F1 score on the held-out test set.</span></div></div><div className="records-panel"><div className="panel-heading"><strong>Recent complaint records</strong><span className="mono">FIRST 100 ROWS</span></div><div className="record-table">{(overview.records || []).slice(0, 8).map((record, index) => <div className="record-row" key={`${record.category}-${index}`}><span className="record-number">{String(index + 1).padStart(2, '0')}</span><span className="record-copy">{record.complaint}</span><span className="tag">{record.category}</span><span className={record.priority === 'HIGH' ? 'tag danger' : 'tag'}>{record.priority}</span></div>)}</div></div></section>;
}
function SignalList({ title, items, color }) { const total = items.reduce((sum, item) => sum + item.value, 0) || 1; return <div className="signal-panel"><div className="panel-heading"><strong>{title}</strong><span className="mono">SHARE</span></div>{items.slice(0, 5).map((item) => <div className="signal-item" key={item.name}><div><span>{item.name}</span><b>{item.value.toLocaleString()}</b></div><div className="signal-track"><i className={color} style={{ width: `${(item.value / total) * 100}%` }}></i></div></div>)}</div>; }
function Stat({ icon, label, value }) { return <div className="stat"><span className="stat-icon">{React.cloneElement(icon, { size: 17 })}</span><span>{label}</span><strong>{value}</strong></div>; }

createRoot(document.getElementById('root')).render(<App />);
