// Navigation & View Switching
const views = document.querySelectorAll('.view');
const navLinks = document.querySelectorAll('.nav-link');
const navTriggers = document.querySelectorAll('[data-nav]');

function switchView(viewName) {
    views.forEach((v) => v.classList.remove('active'));
    const target = document.getElementById('view-' + viewName);
    if (target) target.classList.add('active');

    document.body.classList.toggle('auth-page-active', viewName === 'login' || viewName === 'signup');

    navLinks.forEach((link) => {
        link.classList.toggle('active', link.dataset.nav === viewName);
    });

    if (viewName === 'history') loadHistory();
    if (viewName === 'profile') loadProfileStats();

    window.scrollTo({ top: 0, behavior: 'smooth' });
}

navTriggers.forEach((el) => {
    el.addEventListener('click', (e) => {
        const targetView = el.dataset.nav;
        if (targetView) {
            e.preventDefault();
            switchView(targetView);
        }
    });
});

// Upload & Prediction Elements
const dropZone = document.getElementById('dropZone');
const fileInput = document.getElementById('fileInput');
const browseBtn = document.getElementById('browseBtn');
const previewArea = document.getElementById('previewArea');
const previewImg = document.getElementById('previewImg');
const previewMeta = document.getElementById('previewMeta');
const changeBtn = document.getElementById('changeBtn');
const predictBtn = document.getElementById('predictBtn');
const loadingState = document.getElementById('loadingState');
const errorBox = document.getElementById('errorBox');
const errorMsg = document.getElementById('errorMsg');

// Results Elements
const resultImg = document.getElementById('resultImg');
const resultDisease = document.getElementById('resultDisease');
const confidenceBadge = document.getElementById('confidenceBadge');
const resultDesc = document.getElementById('resultDesc');
const resultTreatment = document.getElementById('resultTreatment');
const checkAnotherBtn = document.getElementById('checkAnotherBtn');

let selectedFile = null;
let currentPreviewUrl = '';
const ALLOWED = ['image/jpeg', 'image/png', 'image/webp', 'image/bmp'];

// Drag & Drop
dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('drag-over');
});

dropZone.addEventListener('dragleave', () => {
    dropZone.classList.remove('drag-over');
});

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('drag-over');
    if (e.dataTransfer.files[0]) handleFile(e.dataTransfer.files[0]);
});

dropZone.addEventListener('click', () => fileInput.click());
browseBtn.addEventListener('click', (e) => {
    e.stopPropagation();
    fileInput.click();
});

fileInput.addEventListener('change', () => {
    if (fileInput.files.length > 0) handleFile(fileInput.files[0]);
});

changeBtn.addEventListener('click', () => {
    resetUpload();
    fileInput.click();
});

checkAnotherBtn.addEventListener('click', () => {
    resetUpload();
    switchView('detect');
});

predictBtn.addEventListener('click', runPrediction);

function handleFile(file) {
    hideError();

    if (!ALLOWED.includes(file.type)) {
        showError('Please upload a JPG, PNG, WEBP, or BMP image.');
        return;
    }
    if (file.size > 16 * 1024 * 1024) {
        showError('File is too large. Maximum allowed size is 16 MB.');
        return;
    }

    selectedFile = file;
    currentPreviewUrl = URL.createObjectURL(file);
    previewImg.src = currentPreviewUrl;
    previewMeta.textContent = file.name + ' · ' + formatSize(file.size);

    dropZone.classList.add('hidden');
    previewArea.classList.remove('hidden');
}

function formatSize(bytes) {
    if (bytes < 1024) return bytes + ' B';
    if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB';
    return (bytes / (1024 * 1024)).toFixed(1) + ' MB';
}

function resetUpload() {
    selectedFile = null;
    fileInput.value = '';
    previewImg.src = '';
    previewArea.classList.add('hidden');
    dropZone.classList.remove('hidden');
    hideError();
}

async function runPrediction() {
    if (!selectedFile) {
        showError('Please select a leaf image first.');
        return;
    }

    hideError();
    loadingState.classList.remove('hidden');
    document.getElementById('scanOverlay').classList.remove('hidden');
    predictBtn.disabled = true;

    const form = new FormData();
    form.append('file', selectedFile);

    try {
        const res = await fetch('/predict', { method: 'POST', body: form });
        const data = await res.json();

        loadingState.classList.add('hidden');
        document.getElementById('scanOverlay').classList.add('hidden');
        predictBtn.disabled = false;

        if (!res.ok || data.error) {
            showError(data.error || 'Prediction failed. Please try again.');
            return;
        }

        resultImg.src = currentPreviewUrl;
        resultDisease.textContent = data.display_name;
        const areaText = data.affected_area_pct > 0 ? ` · ${data.affected_area_pct}% Affected Area` : '';
        confidenceBadge.textContent = data.confidence + '% Confidence' + areaText;
        resultDesc.textContent = data.description;
        resultTreatment.textContent = data.treatment || 'Monitor plant health and maintain proper watering.';
        window.latestDetection = data;

        const gradcamBox = document.getElementById('gradcamBox');
        const gradcamImg = document.getElementById('gradcamImg');
        if (data.gradcam_image) {
            gradcamImg.src = data.gradcam_image;
            gradcamBox.classList.remove('hidden');
        } else {
            gradcamBox.classList.add('hidden');
        }

        const top3Box = document.getElementById('resultTop3Box');
        const top3List = document.getElementById('resultTop3List');
        if (Array.isArray(data.top_predictions) && data.top_predictions.length > 0) {
            top3List.innerHTML = data.top_predictions.map((item) => `
                <div class="top3-row">
                    <span>${item.display_name}</span>
                    <strong>${item.confidence}%</strong>
                    <div class="top3-bar-bg">
                        <div class="top3-bar" style="width: ${Math.min(item.confidence, 100)}%"></div>
                    </div>
                </div>
            `).join('');
            top3Box.classList.remove('hidden');
        } else {
            top3Box.classList.add('hidden');
        }

        switchView('results');
    } catch (err) {
        loadingState.classList.add('hidden');
        document.getElementById('scanOverlay').classList.add('hidden');
        predictBtn.disabled = false;
        showError('Could not reach the server. Make sure Flask is running.');
    }
}

function showError(msg) {
    errorMsg.textContent = msg;
    errorBox.classList.remove('hidden');
}

function hideError() {
    errorBox.classList.add('hidden');
    errorMsg.textContent = '';
}

// Treatment Guide Data & Search
const DISEASES = [
    {
        name: 'Apple Scab',
        crop: 'Apple',
        image: '/assets/diseases/apple_scab.jpg',
        symptoms: 'Olive-green to dark brown velvety lesions on leaves and fruit.',
        treatment: 'Apply protective fungicides early in the season and remove infected leaves.',
        prevention: 'Prune trees for airflow and clear fallen leaves in autumn.'
    },
    {
        name: 'Apple Black Rot',
        crop: 'Apple',
        image: '/assets/diseases/apple_black_rot.jpg',
        symptoms: 'Purple-bordered frog-eye spots on leaves and dark rotting fruit.',
        treatment: 'Prune out dead wood and cankers; apply recommended fungicides.',
        prevention: 'Remove mummified fruit and sanitize pruning tools.'
    },
    {
        name: 'Cedar Apple Rust',
        crop: 'Apple',
        image: '/assets/diseases/apple_cedar_rust.jpg',
        symptoms: 'Bright orange-yellow spots on the upper surface of apple leaves.',
        treatment: 'Use preventive fungicides during spring bud break.',
        prevention: 'Plant rust-resistant varieties and remove nearby juniper hosts.'
    },
    {
        name: 'Tomato Early Blight',
        crop: 'Tomato',
        image: '/assets/diseases/tomato_early_blight.jpg',
        symptoms: 'Dark brown spots with concentric rings on older lower leaves.',
        treatment: 'Remove affected lower leaves and apply copper-based fungicide.',
        prevention: 'Mulch soil to prevent splash and rotate crops yearly.'
    },
    {
        name: 'Tomato Bacterial Spot',
        crop: 'Tomato',
        image: '/assets/diseases/tomato_bacterial_spot.jpg',
        symptoms: 'Small dark water-soaked spots that turn brown or black.',
        treatment: 'Apply copper bactericides and remove heavily spotted foliage.',
        prevention: 'Use disease-free seeds and avoid working with wet plants.'
    },
    {
        name: 'Septoria Leaf Spot',
        crop: 'Tomato',
        image: '/assets/diseases/tomato_septoria_leaf_spot.jpg',
        symptoms: 'Numerous small circular spots with dark borders and gray centers.',
        treatment: 'Prune infected lower leaves and apply targeted fungicides.',
        prevention: 'Mulch around plants and practice 2–3 year crop rotation.'
    },
    {
        name: 'Tomato Target Spot',
        crop: 'Tomato',
        image: '/assets/diseases/tomato_target_spot.jpg',
        symptoms: 'Brown necrotic lesions with concentric rings on leaves.',
        treatment: 'Improve air circulation and apply appropriate fungicides.',
        prevention: 'Avoid overhead irrigation and remove infected plant debris.'
    },
    {
        name: 'Yellow Leaf Curl Virus',
        crop: 'Tomato',
        image: '/assets/diseases/tomato_yellow_leaf_curl.jpg',
        symptoms: 'Upward curling, yellowing leaves and stunted plant growth.',
        treatment: 'Remove infected plants early to protect surrounding crops.',
        prevention: 'Control whitefly populations with sticky traps or netting.'
    },
    {
        name: 'Tomato Mosaic Virus',
        crop: 'Tomato',
        image: '/assets/diseases/tomato_mosaic_virus.jpg',
        symptoms: 'Mottled light and dark green patterns with curled or distorted leaves.',
        treatment: 'Remove infected plants and disinfect tools immediately.',
        prevention: 'Wash hands before handling plants and use resistant cultivars.'
    }
];

const treatmentGrid = document.getElementById('treatmentGrid');
const treatmentSearch = document.getElementById('treatmentSearch');

let activeCropFilter = 'All';

function renderTreatments(filter = '') {
    const q = filter.trim().toLowerCase();
    const filtered = DISEASES.map((d, idx) => ({ ...d, idx })).filter(
        (d) =>
            (activeCropFilter === 'All' || d.crop === activeCropFilter) &&
            (d.name.toLowerCase().includes(q) ||
                d.crop.toLowerCase().includes(q) ||
                d.symptoms.toLowerCase().includes(q))
    );

    if (filtered.length === 0) {
        treatmentGrid.innerHTML = '<p style="color: var(--text-muted);">No matching diseases found.</p>';
        return;
    }

    treatmentGrid.innerHTML = filtered
        .map(
            (d) => `
        <div class="card treatment-card">
            <div class="treatment-card-inner">
                <div class="treatment-thumb-wrap">
                    <img src="${d.image}" alt="${d.name}" class="treatment-thumb" loading="lazy" />
                </div>
                <div class="treatment-body">
                    <div class="treatment-card-top">
                        <h3>${d.name}</h3>
                        <span class="crop-tag">${d.crop}</span>
                    </div>
                    <p class="treatment-symptoms">${d.symptoms}</p>
                    <div class="treatment-footer">
                        <button class="btn btn-outline btn-sm" onclick="openDiseaseModal(${d.idx})" type="button">View Details</button>
                    </div>
                </div>
            </div>
        </div>
    `
        )
        .join('');
}

// Disease Details Modal
const diseaseModal = document.getElementById('diseaseModal');
const modalCloseBtn = document.getElementById('modalCloseBtn');

window.openDiseaseModal = function (idx) {
    const d = DISEASES[idx];
    if (!d) return;
    document.getElementById('modalImg').src = d.image;
    document.getElementById('modalImg').alt = d.name;
    document.getElementById('modalCrop').textContent = d.crop;
    document.getElementById('modalTitle').textContent = d.name;
    document.getElementById('modalSymptoms').textContent = d.symptoms;
    document.getElementById('modalTreatment').textContent = d.treatment;
    document.getElementById('modalPrevention').textContent = d.prevention;
    diseaseModal.classList.remove('hidden');
};

modalCloseBtn.addEventListener('click', () => diseaseModal.classList.add('hidden'));
diseaseModal.addEventListener('click', (e) => {
    if (e.target === diseaseModal) diseaseModal.classList.add('hidden');
});

// Sample Image Gallery (from Test dataset)
const SAMPLES = [
    { name: 'Apple Scab', crop: 'Apple', image: '/assets/diseases/apple_scab.jpg' },
    { name: 'Apple Healthy', crop: 'Apple', image: '/assets/diseases/apple_healthy.jpg' },
    { name: 'Tomato Early Blight', crop: 'Tomato', image: '/assets/diseases/tomato_early_blight.jpg' },
    { name: 'Tomato Healthy', crop: 'Tomato', image: '/assets/diseases/tomato_healthy.jpg' }
];

const sampleGrid = document.getElementById('sampleGrid');
sampleGrid.innerHTML = SAMPLES.map(
    (s, idx) => `
    <div class="card sample-card">
        <div class="sample-img-wrap">
            <img src="${s.image}" alt="${s.name}" loading="lazy" />
        </div>
        <span class="crop-tag" style="align-self: flex-start;">${s.crop}</span>
        <div class="sample-title">${s.name}</div>
        <button class="btn btn-outline btn-sm" onclick="trySampleImage(${idx})" type="button">Try Sample</button>
    </div>
`
).join('');

window.trySampleImage = async function (idx) {
    const s = SAMPLES[idx];
    if (!s) return;
    const res = await fetch(s.image);
    const blob = await res.blob();
    const file = new File([blob], s.image.split('/').pop(), { type: blob.type || 'image/jpeg' });
    handleFile(file);
    runPrediction();
};

// Downloadable Report
document.getElementById('downloadReportBtn').addEventListener('click', () => {
    window.print();
});

treatmentSearch.addEventListener('input', (e) => renderTreatments(e.target.value));
document.querySelectorAll('.filter-pill').forEach((pill) => {
    pill.addEventListener('click', () => {
        document.querySelectorAll('.filter-pill').forEach((p) => p.classList.remove('active'));
        pill.classList.add('active');
        activeCropFilter = pill.dataset.crop || 'All';
        renderTreatments(treatmentSearch.value);
    });
});
renderTreatments();

// Authentication & Session State
let currentUser = null;
let cachedHistory = [];

const guestElements = document.querySelectorAll('.guest-only');
const authElements = document.querySelectorAll('.auth-only');

function updateAuthUI() {
    if (currentUser) {
        guestElements.forEach((el) => el.classList.add('hidden'));
        authElements.forEach((el) => el.classList.remove('hidden'));
        document.getElementById('profileName').textContent = currentUser.full_name;
        document.getElementById('profileEmail').textContent = currentUser.email;
        document.getElementById('profileAvatar').textContent = currentUser.full_name.charAt(0).toUpperCase();
        document.getElementById('profileJoined').textContent = (currentUser.created_at || '').split(' ')[0] || '-';
    } else {
        guestElements.forEach((el) => el.classList.remove('hidden'));
        authElements.forEach((el) => el.classList.add('hidden'));
    }
}

async function checkSession() {
    try {
        const res = await fetch('/api/me');
        const data = await res.json();
        currentUser = data.user || null;
        updateAuthUI();
        if (currentUser) {
            switchView('home');
        }
    } catch (err) {
        currentUser = null;
        updateAuthUI();
    }
}

// Show/Hide Password
document.querySelectorAll('.toggle-pw').forEach((btn) => {
    btn.addEventListener('click', () => {
        const input = document.getElementById(btn.dataset.target);
        if (!input) return;
        const isPw = input.type === 'password';
        input.type = isPw ? 'text' : 'password';
        btn.textContent = isPw ? 'Hide' : 'Show';
    });
});

// Login Form
const loginForm = document.getElementById('loginForm');
const loginError = document.getElementById('loginError');

loginForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    loginError.classList.add('hidden');

    const email = document.getElementById('loginEmail').value.trim();
    const password = document.getElementById('loginPassword').value;
    const remember = document.getElementById('loginRemember').checked;

    try {
        const res = await fetch('/api/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password, remember })
        });
        const data = await res.json();
        if (!res.ok) {
            loginError.textContent = data.error || 'Login failed.';
            loginError.classList.remove('hidden');
            return;
        }
        currentUser = data.user;
        updateAuthUI();
        loginForm.reset();
        switchView('detect');
    } catch (err) {
        loginError.textContent = 'Could not reach server.';
        loginError.classList.remove('hidden');
    }
});

// Signup Form
const signupForm = document.getElementById('signupForm');
const signupError = document.getElementById('signupError');

signupForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    signupError.classList.add('hidden');

    const full_name = document.getElementById('signupName').value.trim();
    const email = document.getElementById('signupEmail').value.trim();
    const password = document.getElementById('signupPassword').value;
    const confirm = document.getElementById('signupConfirm').value;

    if (password !== confirm) {
        signupError.textContent = 'Passwords do not match.';
        signupError.classList.remove('hidden');
        return;
    }

    try {
        const res = await fetch('/api/signup', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ full_name, email, password })
        });
        const data = await res.json();
        if (!res.ok) {
            signupError.textContent = data.error || 'Signup failed.';
            signupError.classList.remove('hidden');
            return;
        }
        currentUser = data.user;
        updateAuthUI();
        signupForm.reset();
        switchView('detect');
    } catch (err) {
        signupError.textContent = 'Could not reach server.';
        signupError.classList.remove('hidden');
    }
});

// Logout
async function handleLogout() {
    await fetch('/api/logout', { method: 'POST' });
    currentUser = null;
    cachedHistory = [];
    updateAuthUI();
    switchView('home');
}

document.getElementById('navLogoutBtn').addEventListener('click', handleLogout);
document.getElementById('profileLogoutBtn').addEventListener('click', handleLogout);

// History
const historyList = document.getElementById('historyList');
const historySearch = document.getElementById('historySearch');
const clearHistoryBtn = document.getElementById('clearHistoryBtn');

async function loadHistory() {
    if (!currentUser) return;
    try {
        const res = await fetch('/api/history');
        const data = await res.json();
        cachedHistory = data.history || [];
        renderHistory(historySearch.value);
    } catch (err) {
        historyList.innerHTML = '<p style="color: var(--text-muted);">Could not load history.</p>';
    }
}

function renderHistory(filter = '') {
    const total = cachedHistory.length;
    const healthy = cachedHistory.filter((h) => h.severity === 'None' || h.disease_name.toLowerCase().includes('healthy')).length;
    const diseased = total - healthy;
    document.getElementById('statTotal').textContent = total;
    document.getElementById('statHealthy').textContent = healthy;
    document.getElementById('statDiseased').textContent = diseased;

    const q = filter.trim().toLowerCase();
    const items = cachedHistory.filter(
        (h) =>
            h.disease_name.toLowerCase().includes(q) ||
            h.plant_name.toLowerCase().includes(q)
    );

    if (items.length === 0) {
        historyList.innerHTML = '<p style="color: var(--text-muted);">No detection records found.</p>';
        return;
    }

    historyList.innerHTML = items
        .map(
            (h) => `
        <div class="card history-card">
            <div class="history-card-top">
                <span class="crop-tag">${h.plant_name}</span>
                <span class="history-date">${h.created_at}</span>
            </div>
            <h3>${h.disease_name}</h3>
            <div class="history-conf">${h.confidence}% Confidence · ${h.severity}</div>
            <p class="history-desc">${h.description}</p>
        </div>
    `
        )
        .join('');
}

historySearch.addEventListener('input', (e) => renderHistory(e.target.value));

clearHistoryBtn.addEventListener('click', async () => {
    await fetch('/api/history', { method: 'DELETE' });
    cachedHistory = [];
    renderHistory();
});

async function loadProfileStats() {
    if (!currentUser) return;
    document.getElementById('editFullName').value = currentUser.full_name || '';

    try {
        const res = await fetch('/api/history');
        const data = await res.json();
        const records = data.history || [];

        const total = records.length;
        const healthy = records.filter(
            (h) => h.severity === 'None' || h.disease_name.toLowerCase().includes('healthy')
        ).length;
        const diseased = total - healthy;
        const lastScan = total > 0 ? records[0].created_at.split(' ')[0] : '—';

        document.getElementById('profileTotalScans').textContent = total;
        document.getElementById('profileHealthyScans').textContent = healthy;
        document.getElementById('profileDiseaseScans').textContent = diseased;
        document.getElementById('profileLastScan').textContent = lastScan;

        // Recent Activity (last 5)
        const recentEl = document.getElementById('profileRecentList');
        if (records.length === 0) {
            recentEl.innerHTML = '<p style="color: var(--text-muted); font-size: 0.9rem;">No scans yet. Upload a leaf image to get started.</p>';
        } else {
            recentEl.innerHTML = records.slice(0, 5).map((r) => `
                <div class="activity-item">
                    <div>
                        <div class="activity-title">${r.disease_name}</div>
                        <div class="activity-meta">${r.created_at} · ${r.confidence}% Confidence</div>
                    </div>
                    <span class="crop-tag">${r.severity === 'None' ? 'Healthy' : r.severity}</span>
                </div>
            `).join('');
        }

        // Scan Analytics
        const analyticsEl = document.getElementById('profileAnalytics');
        if (total === 0) {
            analyticsEl.innerHTML = '<p style="color: var(--text-muted); font-size: 0.9rem;">Scan at least one leaf to view your analytics.</p>';
        } else {
            const appleCount = records.filter((r) => r.plant_name.toLowerCase() === 'apple').length;
            const tomatoCount = records.filter((r) => r.plant_name.toLowerCase() === 'tomato').length;
            const healthyPct = Math.round((healthy / total) * 100);
            const applePct = Math.round((appleCount / total) * 100);

            analyticsEl.innerHTML = `
                <div>
                    <div class="analytics-row-head">
                        <span>Healthy vs Diseased</span>
                        <span>${healthyPct}% Healthy</span>
                    </div>
                    <div class="analytics-bar-bg">
                        <div class="analytics-bar-fill" style="width: ${healthyPct}%"></div>
                    </div>
                </div>
                <div>
                    <div class="analytics-row-head">
                        <span>Apple vs Tomato Scans</span>
                        <span>${appleCount} Apple · ${tomatoCount} Tomato</span>
                    </div>
                    <div class="analytics-bar-bg">
                        <div class="analytics-bar-fill" style="width: ${applePct}%"></div>
                    </div>
                </div>
            `;
        }
    } catch (err) {
        // ignore
    }
}

document.getElementById('scrollToSettingsBtn').addEventListener('click', () => {
    document.getElementById('accountSettingsSection').scrollIntoView({ behavior: 'smooth' });
});

// Edit Profile Name
document.getElementById('editProfileForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const msgEl = document.getElementById('editProfileMsg');
    msgEl.classList.add('hidden');
    msgEl.classList.remove('is-error');

    const full_name = document.getElementById('editFullName').value.trim();
    const res = await fetch('/api/profile', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ full_name })
    });
    const data = await res.json();
    if (!res.ok) {
        msgEl.textContent = data.error || 'Could not update name.';
        msgEl.classList.add('is-error');
    } else {
        currentUser = data.user;
        updateAuthUI();
        msgEl.textContent = 'Name updated successfully.';
    }
    msgEl.classList.remove('hidden');
});

// Change Password
document.getElementById('changePasswordForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const msgEl = document.getElementById('changePasswordMsg');
    msgEl.classList.add('hidden');
    msgEl.classList.remove('is-error');

    const current_password = document.getElementById('currentPassword').value;
    const new_password = document.getElementById('newPassword').value;
    const res = await fetch('/api/profile/password', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ current_password, new_password })
    });
    const data = await res.json();
    if (!res.ok) {
        msgEl.textContent = data.error || 'Could not update password.';
        msgEl.classList.add('is-error');
    } else {
        e.target.reset();
        msgEl.textContent = 'Password updated.';
    }
    msgEl.classList.remove('hidden');
});

// Export My Data
document.getElementById('exportDataBtn').addEventListener('click', async () => {
    const res = await fetch('/api/profile/export');
    const data = await res.json();
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'plant-disease-detection-data.json';
    a.click();
    URL.revokeObjectURL(url);
});

// Delete Account
document.getElementById('deleteAccountBtn').addEventListener('click', async () => {
    if (!confirm('Are you sure you want to permanently delete your account and all detection history?')) return;
    const res = await fetch('/api/profile/delete', { method: 'DELETE' });
    if (res.ok) {
        currentUser = null;
        cachedHistory = [];
        updateAuthUI();
        switchView('home');
    }
});

document.body.classList.add('auth-page-active');
checkSession();

// Scroll-Triggered Reveal Animations
const revealObserver = new IntersectionObserver(
    (entries) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                entry.target.classList.add('is-visible');
                revealObserver.unobserve(entry.target);
            }
        });
    },
    { threshold: 0.12 }
);

function initScrollReveals() {
    const targets = document.querySelectorAll(
        '.strip-card, .dark-cta-banner, .tech-card, .pipeline-step, .model-specs-card, .sample-card, .treatment-card, .stat-card, .dash-panel'
    );
    targets.forEach((el, idx) => {
        el.classList.add('reveal');
        const delayClass = 'reveal-delay-' + ((idx % 4) + 1);
        el.classList.add(delayClass);
        revealObserver.observe(el);
    });
}

initScrollReveals();

// Language Preference
const langSelect = document.getElementById('langSelect');
const savedLang = localStorage.getItem('leafguard_lang') || 'en-US';
langSelect.value = savedLang;
langSelect.addEventListener('change', () => {
    localStorage.setItem('leafguard_lang', langSelect.value);
});

// Speech Synthesis Helper (splits Hindi & English chunks so English words are pronounced naturally)
function speakText(text) {
    if (!('speechSynthesis' in window)) {
        alert('Text-to-speech is not supported in this browser.');
        return;
    }
    window.speechSynthesis.cancel();
    const selectedLang = langSelect.value || 'en-US';
    if (!selectedLang.startsWith('hi')) {
        const utter = new SpeechSynthesisUtterance(text);
        utter.lang = selectedLang;
        window.speechSynthesis.speak(utter);
        return;
    }

    // Split into Devanagari vs Latin/English segments
    const segments = text.match(/[\u0900-\u097F\u0964\s0-9.,?!:;-]+|[A-Za-z0-9.,?!:;'"()%\s-]+/g) || [text];
    segments.forEach((seg) => {
        const trimmed = seg.trim();
        if (!trimmed) return;
        const hasHindi = /[\u0900-\u097F]/.test(trimmed);
        const utter = new SpeechSynthesisUtterance(trimmed);
        utter.lang = hasHindi ? 'hi-IN' : 'en-US';
        window.speechSynthesis.speak(utter);
    });
}

// Listen to Diagnosis
document.getElementById('listenDiagnosisBtn').addEventListener('click', () => {
    const d = window.latestDetection;
    if (!d) return;
    const summary = `Detected ${d.display_name} with ${d.confidence} percent confidence. ${d.description} Recommended action: ${d.treatment}`;
    speakText(summary);
});

// LeafGuard Assistant Chat & Voice
const chatToggleBtn = document.getElementById('chatToggleBtn');
const chatPanel = document.getElementById('chatPanel');
const closeChatBtn = document.getElementById('closeChatBtn');
const clearChatBtn = document.getElementById('clearChatBtn');
const chatForm = document.getElementById('chatForm');
const chatInput = document.getElementById('chatInput');
const chatMessages = document.getElementById('chatMessages');
const voiceInputBtn = document.getElementById('voiceInputBtn');
const speakLastBtn = document.getElementById('speakLastBtn');

let lastBotReply = '';

chatToggleBtn.addEventListener('click', () => chatPanel.classList.toggle('hidden'));
closeChatBtn.addEventListener('click', () => chatPanel.classList.add('hidden'));
clearChatBtn.addEventListener('click', () => {
    chatMessages.innerHTML = '<div class="chat-msg bot">Chat cleared. Ask me about Apple or Tomato leaf diseases.</div>';
    lastBotReply = '';
});

function appendChatMsg(text, sender) {
    const div = document.createElement('div');
    div.className = 'chat-msg ' + sender;
    div.textContent = text;
    chatMessages.appendChild(div);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

async function sendChatMessage(text) {
    if (!text.trim()) return;
    appendChatMsg(text, 'user');
    chatInput.value = '';

    try {
        const res = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                message: text,
                language: langSelect.value,
                latest_detection: window.latestDetection || null
            })
        });
        const data = await res.json();
        lastBotReply = data.reply || data.error || 'Sorry, I could not process that.';
        appendChatMsg(lastBotReply, 'bot');
    } catch (err) {
        appendChatMsg('Could not reach the server.', 'bot');
    }
}

chatForm.addEventListener('submit', (e) => {
    e.preventDefault();
    sendChatMessage(chatInput.value);
});

document.querySelectorAll('.chat-chip').forEach((chip) => {
    chip.addEventListener('click', () => sendChatMessage(chip.textContent));
});

speakLastBtn.addEventListener('click', () => {
    if (lastBotReply) speakText(lastBotReply);
});

// Voice Input (Web Speech API)
const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
if (SpeechRec) {
    const recognition = new SpeechRec();
    recognition.interimResults = false;

    voiceInputBtn.addEventListener('click', () => {
        recognition.lang = langSelect.value || 'en-US';
        voiceInputBtn.classList.add('listening');
        recognition.start();
    });

    recognition.onresult = (event) => {
        const transcript = event.results[0][0].transcript;
        chatInput.value = transcript;
        voiceInputBtn.classList.remove('listening');
    };

    recognition.onerror = () => voiceInputBtn.classList.remove('listening');
    recognition.onend = () => voiceInputBtn.classList.remove('listening');
} else {
    voiceInputBtn.addEventListener('click', () => {
        alert('Speech recognition is not supported in this browser. Please type your question.');
    });
}

// Disease Comparison Lab
const compareSelectA = document.getElementById('compareSelectA');
const compareSelectB = document.getElementById('compareSelectB');
const comparisonGrid = document.getElementById('comparisonGrid');

function initComparisonLab() {
    const options = DISEASES.map((d, i) => `<option value="${i}">${d.name} (${d.crop})</option>`).join('');
    compareSelectA.innerHTML = options;
    compareSelectB.innerHTML = options;
    compareSelectA.value = '0';
    compareSelectB.value = '3';
    renderComparison();
}

function renderComparison() {
    const a = DISEASES[Number(compareSelectA.value) || 0];
    const b = DISEASES[Number(compareSelectB.value) || 0];
    comparisonGrid.innerHTML = [a, b]
        .map(
            (d) => `
        <div class="compare-col">
            <img src="${d.image}" alt="${d.name}" loading="lazy" />
            <span class="crop-tag">${d.crop}</span>
            <h4>${d.name}</h4>
            <p><strong>Symptoms:</strong> ${d.symptoms}</p>
            <p><strong>Treatment:</strong> ${d.treatment}</p>
            <p><strong>Prevention:</strong> ${d.prevention}</p>
        </div>
    `
        )
        .join('');
}

compareSelectA.addEventListener('change', renderComparison);
compareSelectB.addEventListener('change', renderComparison);
initComparisonLab();

// Weather-Based Disease Risk Alerts (Open-Meteo Live API)
const weatherCitySelect = document.getElementById('weatherCitySelect');
const weatherRiskBody = document.getElementById('weatherRiskBody');

async function loadWeatherRisk() {
    const [lat, lon] = (weatherCitySelect.value || '28.61,77.20').split(',');
    try {
        const res = await fetch(`/api/weather?lat=${lat}&lon=${lon}`);
        const data = await res.json();
        if (!res.ok || data.error) throw new Error(data.error || 'Weather error');

        weatherRiskBody.innerHTML = `
            <div class="weather-metric"><strong>${data.temperature}°C</strong><span>Current Temperature</span></div>
            <div class="weather-metric"><strong>${data.humidity}%</strong><span>Relative Humidity</span></div>
            <div class="weather-metric"><strong>${data.risk}</strong><span>${data.note}</span></div>
        `;
    } catch (err) {
        weatherRiskBody.innerHTML = '<p style="color: var(--text-muted); font-size: 0.9rem;">Live weather data unavailable offline.</p>';
    }
}

weatherCitySelect.addEventListener('change', loadWeatherRisk);
loadWeatherRisk();

// Live Camera Capture
const cameraBtn = document.getElementById('cameraBtn');
const cameraModal = document.getElementById('cameraModal');
const cameraVideo = document.getElementById('cameraVideo');
const cameraCanvas = document.getElementById('cameraCanvas');
const capturePhotoBtn = document.getElementById('capturePhotoBtn');
const cameraCloseBtn = document.getElementById('cameraCloseBtn');
const cameraCancelBtn = document.getElementById('cameraCancelBtn');
let cameraStream = null;

function stopCamera() {
    if (cameraStream) {
        cameraStream.getTracks().forEach((t) => t.stop());
        cameraStream = null;
    }
    cameraModal.classList.add('hidden');
}

cameraBtn.addEventListener('click', async (e) => {
    e.stopPropagation();
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
        showError('Camera is not supported in this browser. Please choose an image file.');
        return;
    }
    try {
        cameraStream = await navigator.mediaDevices.getUserMedia({
            video: { facingMode: 'environment' }
        });
        cameraVideo.srcObject = cameraStream;
        cameraModal.classList.remove('hidden');
    } catch (err) {
        showError('Camera permission denied or no camera found.');
    }
});

capturePhotoBtn.addEventListener('click', () => {
    if (!cameraVideo.videoWidth) return;
    cameraCanvas.width = cameraVideo.videoWidth;
    cameraCanvas.height = cameraVideo.videoHeight;
    cameraCanvas.getContext('2d').drawImage(cameraVideo, 0, 0);
    cameraCanvas.toBlob((blob) => {
        if (!blob) return;
        const file = new File([blob], 'camera-leaf.jpg', { type: 'image/jpeg' });
        stopCamera();
        handleFile(file);
        runPrediction();
    }, 'image/jpeg', 0.92);
});

cameraCloseBtn.addEventListener('click', stopCamera);
cameraCancelBtn.addEventListener('click', stopCamera);
