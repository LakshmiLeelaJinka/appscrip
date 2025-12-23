const API_BASE_URL = '/api/v1';

const sectorInput = document.getElementById('sectorInput');
const analyzeBtn = document.getElementById('analyzeBtn');
const loadingDiv = document.getElementById('loading');
const resultsSection = document.getElementById('resultsSection');
const reportContent = document.getElementById('reportContent');
const downloadBtn = document.getElementById('downloadBtn');

let currentReportMd = "";
let currentSector = "";

async function getAuthToken() {
    let token = localStorage.getItem('access_token');
    if (!token) {
        try {
            const response = await fetch(`${API_BASE_URL}/token`, {
                method: 'POST'
            });
            const data = await response.json();
            token = data.access_token;
            localStorage.setItem('access_token', token);
        } catch (error) {
            console.error('Failed to get guest token:', error);
            alert('Authentication failed. Please refresh the page.');
        }
    }
    return token;
}

async function analyzeSector() {
    const sector = sectorInput.value.trim();
    if (!sector) {
        alert('Please enter a sector name.');
        return;
    }

    // UI Updates
    analyzeBtn.disabled = true;
    loadingDiv.classList.remove('hidden');
    resultsSection.classList.add('hidden');
    
    try {
        const token = await getAuthToken();
        
        const response = await fetch(`${API_BASE_URL}/analyze/${encodeURIComponent(sector)}`, {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });

        if (response.status === 401) {
            // Token expired or invalid, clear and retry once
            localStorage.removeItem('access_token');
            const newToken = await getAuthToken();
            const retryResponse = await fetch(`${API_BASE_URL}/analyze/${encodeURIComponent(sector)}`, {
                headers: {
                    'Authorization': `Bearer ${newToken}`
                }
            });
            handleResponse(retryResponse, sector);
        } else if (response.status === 429) {
             throw new Error("Rate limit exceeded. Please wait a moment.");
        } else {
            await handleResponse(response, sector);
        }

    } catch (error) {
        alert(error.message);
    } finally {
        analyzeBtn.disabled = false;
        loadingDiv.classList.add('hidden');
    }
}

async function handleResponse(response, sector) {
    if (!response.ok) {
        throw new Error(`API Error: ${response.statusText}`);
    }
    const data = await response.json();
    currentReportMd = data.report;
    currentSector = data.sector;
    
    // Render Markdown
    reportContent.innerHTML = marked.parse(currentReportMd);
    
    resultsSection.classList.remove('hidden');
}

function downloadReport() {
    if (!currentReportMd) return;
    
    const blob = new Blob([currentReportMd], { type: 'text/markdown' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${currentSector.replace(/\s+/g, '_')}_Market_Analysis.md`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}

analyzeBtn.addEventListener('click', analyzeSector);
sectorInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') analyzeSector();
});
downloadBtn.addEventListener('click', downloadReport);

// Initial Auth check
getAuthToken();
