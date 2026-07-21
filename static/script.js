const terminal = document.getElementById('terminal-output');

function appendToTerminal(text, className = '') {
    const p = document.createElement('p');
    p.textContent = text;
    if (className) p.className = className;
    terminal.appendChild(p);
    terminal.scrollTop = terminal.scrollHeight;
}

async function runStage(stage) {
    const btn = document.getElementById(`btn-${stage}`);
    const loader = document.getElementById(`loader-${stage}`);
    
    // UI Loading State
    btn.classList.add('active');
    loader.style.display = 'block';
    
    let endpoint = '';
    let stageName = '';
    
    let method = 'POST';
    
    switch(stage) {
        case 'generate':
            endpoint = '/api/generate';
            stageName = 'Data Generation';
            break;
        case 'train':
            endpoint = '/api/train';
            stageName = 'Model Training';
            break;
        case 'simulate':
            endpoint = '/api/simulate';
            stageName = 'Traffic Simulation';
            break;
        case 'simulate-drift':
            endpoint = '/api/simulate-drift';
            stageName = 'Drift Simulation';
            break;
        case 'monitor':
            endpoint = '/api/monitor';
            stageName = 'Drift Monitoring';
            break;
        case 'results':
            endpoint = '/api/results';
            stageName = 'View Results';
            method = 'GET';
            break;
        case 'visualizations':
            endpoint = '/api/visualizations';
            stageName = 'Visualizations';
            break;
    }
    
    appendToTerminal(`[SYS] Starting ${stageName}...`, 'sys-msg');
    
    try {
        const response = await fetch(endpoint, { method: method });
        const data = await response.json();
        
        if (response.ok) {
            appendToTerminal(data.output || data.message || `Successfully completed ${stageName}.`, 'success-msg');
            
            if (stage === 'results' && data.results) {
                const tabPanel = document.getElementById('tabular-results');
                const thead = document.querySelector('#results-table thead');
                const tbody = document.querySelector('#results-table tbody');
                
                thead.innerHTML = '';
                tbody.innerHTML = '';
                
                if (data.results.length > 0) {
                    const keys = Object.keys(data.results[0]);
                    const headerRow = document.createElement('tr');
                    keys.forEach(k => {
                        const th = document.createElement('th');
                        th.textContent = k;
                        th.style.padding = '0.5rem';
                        th.style.borderBottom = '1px solid rgba(255,255,255,0.1)';
                        headerRow.appendChild(th);
                    });
                    thead.appendChild(headerRow);
                    
                    data.results.forEach(row => {
                        const tr = document.createElement('tr');
                        keys.forEach(k => {
                            const td = document.createElement('td');
                            td.textContent = row[k];
                            td.style.padding = '0.5rem';
                            td.style.borderBottom = '1px solid rgba(255,255,255,0.1)';
                            tr.appendChild(td);
                        });
                        tbody.appendChild(tr);
                    });
                }
                tabPanel.style.display = 'block';
            }
            
            if (stage === 'visualizations') {
                const imgPanel = document.getElementById('drift-visualization');
                const img = document.getElementById('drift-img');
                img.src = `/static/drift_comparison.png?t=${new Date().getTime()}`;
                imgPanel.style.display = 'block';
            }
        } else {
            appendToTerminal(`[ERROR] ${data.detail || 'Unknown error'}`, 'error-msg');
        }
    } catch (err) {
        appendToTerminal(`[ERROR] Connection failed: ${err.message}`, 'error-msg');
    } finally {
        loader.style.display = 'none';
        btn.classList.remove('active');
    }
}
