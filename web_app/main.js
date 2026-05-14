// main.js - handles image upload, preview, prediction, and result display

// grab all the elements we need
const dropZone      = document.getElementById('dropZone');
const fileInput     = document.getElementById('fileInput');
const browseBtn     = document.getElementById('browseBtn');
const previewArea   = document.getElementById('previewArea');
const previewImg    = document.getElementById('previewImg');
const previewMeta   = document.getElementById('previewMeta');
const changeBtn     = document.getElementById('changeBtn');
const predictBtn    = document.getElementById('predictBtn');
const errorBox      = document.getElementById('errorBox');
const errorMsg      = document.getElementById('errorMsg');
const resultCard    = document.getElementById('resultCard');
const loadingState  = document.getElementById('loadingState');
const resultContent = document.getElementById('resultContent');
const resultBadge   = document.getElementById('resultBadge');
const resultDisease = document.getElementById('resultDisease');
const confidenceText = document.getElementById('confidenceText');
const confidenceBar  = document.getElementById('confidenceBar');
const severityValue  = document.getElementById('severityValue');
const resultDesc     = document.getElementById('resultDesc');
const resetBtn       = document.getElementById('resetBtn');

let selectedFile = null;

// drag and drop events
dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('drag-over');
});
dropZone.addEventListener('dragleave', () => dropZone.classList.remove('drag-over'));
dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('drag-over');
    if (e.dataTransfer.files[0]) handleFile(e.dataTransfer.files[0]);
});

// clicking the drop zone or browse button opens the file dialog
dropZone.addEventListener('click', () => fileInput.click());
browseBtn.addEventListener('click', (e) => { e.stopPropagation(); fileInput.click(); });
fileInput.addEventListener('change', () => {
    if (fileInput.files.length > 0) handleFile(fileInput.files[0]);
});

// reset buttons
changeBtn.addEventListener('click', () => { reset(); fileInput.click(); });
resetBtn.addEventListener('click', reset);
predictBtn.addEventListener('click', runPrediction);

const ALLOWED = ['image/jpeg', 'image/png', 'image/webp', 'image/bmp'];

function handleFile(file) {
    hideError();
    hideResult();

    if (!ALLOWED.includes(file.type)) {
        showError('Please upload a JPG, PNG, WEBP, or BMP image.');
        return;
    }
    if (file.size > 16 * 1024 * 1024) {
        showError('File is too large. Max allowed size is 16 MB.');
        return;
    }

    selectedFile = file;
    previewImg.src = URL.createObjectURL(file);
    previewMeta.textContent = file.name + ' · ' + formatSize(file.size);
    dropZone.classList.add('hidden');
    previewArea.classList.remove('hidden');
}

function formatSize(bytes) {
    if (bytes < 1024) return bytes + ' B';
    if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB';
    return (bytes / (1024 * 1024)).toFixed(1) + ' MB';
}

function reset() {
    selectedFile = null;
    fileInput.value = '';
    previewImg.src = '';
    previewArea.classList.add('hidden');
    dropZone.classList.remove('hidden');
    hideResult();
    hideError();
}

async function runPrediction() {
    if (!selectedFile) {
        showError('Please select an image first.');
        return;
    }

    hideError();
    resultCard.classList.remove('hidden');
    resultCard.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    loadingState.classList.remove('hidden');
    resultContent.classList.add('hidden');

    const form = new FormData();
    form.append('file', selectedFile);

    try {
        const res  = await fetch('/predict', { method: 'POST', body: form });
        const data = await res.json();

        loadingState.classList.add('hidden');

        if (!res.ok || data.error) {
            hideResult();
            showError(data.error || 'Something went wrong. Please try again.');
            return;
        }

        showResult(data);
    } catch (err) {
        loadingState.classList.add('hidden');
        hideResult();
        showError('Could not reach the server. Make sure Flask is running.');
    }
}

function showResult(data) {
    // badge and disease name
    resultBadge.textContent = data.severity === 'None' ? 'Healthy' : 'Disease · ' + data.severity;
    resultBadge.className = 'result-badge badge-' + data.color;
    resultDisease.textContent = data.display_name;

    // confidence bar - use double rAF so the CSS transition actually plays
    confidenceText.textContent = data.confidence + '%';
    confidenceBar.style.width = '0%';
    requestAnimationFrame(() => requestAnimationFrame(() => {
        const color = data.confidence >= 80 ? '#22c55e'
                    : data.confidence >= 55 ? '#f97316'
                    : '#ef4444';
        confidenceBar.style.background = `linear-gradient(90deg, ${color}, ${color}99)`;
        confidenceBar.style.width = Math.min(data.confidence, 100) + '%';
    }));

    // severity colour
    const severityColors = {
        'None': 'severity-none',
        'Moderate': 'severity-moderate',
        'High': 'severity-high',
        'Critical': 'severity-critical',
        'Unknown': 'severity-unknown'
    };
    severityValue.textContent = data.severity;
    severityValue.className = 'severity-value ' + (severityColors[data.severity] || 'severity-unknown');

    // description
    resultDesc.textContent = data.description;

    resultContent.classList.remove('hidden');
}

function hideResult() {
    resultCard.classList.add('hidden');
    resultContent.classList.add('hidden');
}

function showError(msg) {
    errorMsg.textContent = msg;
    errorBox.classList.remove('hidden');
}

function hideError() {
    errorBox.classList.add('hidden');
    errorMsg.textContent = '';
}
