// Navigation & View Switching
const views = document.querySelectorAll('.view');
const navLinks = document.querySelectorAll('.nav-link');
const navTriggers = document.querySelectorAll('[data-nav]');

function switchView(viewName) {
    if (viewName !== 'results' && typeof stopDiagnosisSpeech === 'function') {
        stopDiagnosisSpeech();
    }
    if (typeof closeHistoryModal === 'function') {
        closeHistoryModal();
    }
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
const matchStatusBadge = document.getElementById('matchStatusBadge');
const causeTagBadge = document.getElementById('causeTagBadge');
const resultDesc = document.getElementById('resultDesc');
const resultWhyText = document.getElementById('resultWhyText');
const resultSignsText = document.getElementById('resultSignsText');
const intensityCard = document.getElementById('intensityCard');
const intensityBadge = document.getElementById('intensityBadge');
const intensityMeter = document.getElementById('intensityMeter');
const intensityHeadline = document.getElementById('intensityHeadline');
const intensityNote = document.getElementById('intensityNote');
const damageEstimateText = document.getElementById('damageEstimateText');
const stepDoToday = document.getElementById('stepDoToday');
const stepHowToTreat = document.getElementById('stepHowToTreat');
const stepPreventSpread = document.getElementById('stepPreventSpread');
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

const RESULTS_UI_TEXT = {
    en: {
        bannerTitle: 'Leaf Check Complete!',
        bannerSub: 'Here is a simple guide to what was found, how serious it is, and what to do next.',
        gradcamLabel: 'Where the Problem Was Spotted',
        gradcamLegend: 'Red and yellow areas show the spots this check focused on.',
        resultLabel: 'Leaf Check Result',
        aboutHeading: 'What Is Happening to Your Leaf?',
        whyLabel: 'Why It Happens',
        signsLabel: 'What to Look For',
        intensityHeading: 'How Intense Is the Disease?',
        cureHeading: 'How to Cure & Stop It',
        step1: 'Do Today (Immediate Care)',
        step2: 'How to Treat',
        step3: 'Prevent Spread',
        checkAnother: 'Check Another Image',
        downloadReport: 'Download Report',
        listenPlay: '▶ Listen to Summary',
        listenPause: '⏸ Pause',
        listenResume: '▶ Resume',
        listenStop: '⏹ Stop',
    },
    hi: {
        bannerTitle: 'पत्ती की जांच पूरी हुई!',
        bannerSub: 'यहां सरल भाषा में जानें कि पत्ती में क्या समस्या है, यह कितनी गंभीर है और इसे कैसे ठीक करें।',
        gradcamLabel: 'समस्या कहां दिखी',
        gradcamLegend: 'लाल और पीले रंग वाले हिस्से वे जगह हैं जहां जांच ने ध्यान दिया।',
        resultLabel: 'पत्ती की जांच का परिणाम',
        aboutHeading: 'आपकी पत्ती में क्या समस्या है?',
        whyLabel: 'यह क्यों होता है',
        signsLabel: 'पहचान के लक्षण',
        intensityHeading: 'रोग कितना गंभीर है?',
        cureHeading: 'इलाज और बचाव के आसान कदम',
        step1: 'आज क्या करें (तुरंत देखभाल)',
        step2: 'इलाज कैसे करें',
        step3: 'फैलाव कैसे रोकें',
        checkAnother: 'दूसरी पत्ती जांचें',
        downloadReport: 'रिपोर्ट डाउनलोड करें',
        listenPlay: '▶ सारांश सुनें',
        listenPause: '⏸ रोकें',
        listenResume: '▶ फिर सुनें',
        listenStop: '⏹ बंद करें',
    },
};

function getResultsLangKey() {
    const sel = document.getElementById('langSelect');
    return sel && sel.value.startsWith('hi') ? 'hi' : 'en';
}

function renderFarmerResults(data) {
    if (!data) return;
    const langKey = getResultsLangKey();
    const ui = RESULTS_UI_TEXT[langKey];

    document.getElementById('resultsBannerTitle').textContent = ui.bannerTitle;
    document.getElementById('resultsBannerSub').textContent = ui.bannerSub;
    document.getElementById('gradcamLabel').textContent = ui.gradcamLabel;
    document.getElementById('gradcamLegend').textContent = ui.gradcamLegend;
    document.getElementById('resultLabel').textContent = ui.resultLabel;
    document.getElementById('aboutDiseaseHeading').textContent = ui.aboutHeading;
    document.getElementById('resultWhyLabel').textContent = ui.whyLabel;
    document.getElementById('resultSignsLabel').textContent = ui.signsLabel;
    document.getElementById('intensityHeading').textContent = ui.intensityHeading;
    document.getElementById('cureHeading').textContent = ui.cureHeading;
    document.getElementById('step1Label').textContent = ui.step1;
    document.getElementById('step2Label').textContent = ui.step2;
    document.getElementById('step3Label').textContent = ui.step3;
    checkAnotherBtn.textContent = ui.checkAnother;
    document.getElementById('downloadReportBtn').textContent = ui.downloadReport;
    if (typeof updateSpeechControlsUI === 'function') {
        updateSpeechControlsUI();
    } else {
        document.getElementById('listenDiagnosisBtn').textContent = ui.listenPlay;
    }

    const report = data.farmer_report || {};
    const localized = report[langKey] || {};
    const intensityMeta = report.intensity_meta || { tier: 'mild', level: 2 };

    // Block A: What Is Wrong (Explanatory)
    resultDisease.textContent = localized.display_name || data.display_name || '';
    matchStatusBadge.textContent = localized.match_label || '';
    matchStatusBadge.classList.toggle('hidden', !matchStatusBadge.textContent);
    causeTagBadge.textContent = localized.cause_tag || '';
    causeTagBadge.classList.toggle('hidden', !causeTagBadge.textContent);

    resultDesc.textContent = localized.what_is_it || data.description || '';
    resultWhyText.textContent = localized.why_it_happens || '';
    resultSignsText.textContent = localized.signs_to_check || '';

    // Block B: How Intense Is the Disease
    intensityCard.classList.remove('tier-healthy', 'tier-mild', 'tier-serious', 'tier-urgent');
    intensityCard.classList.add('tier-' + (intensityMeta.tier || 'mild'));

    const segments = intensityMeter.querySelectorAll('.intensity-seg');
    const filledCount = Math.max(1, Math.min(4, Number(intensityMeta.level) || 2));
    segments.forEach((seg, idx) => {
        seg.classList.toggle('filled', idx < filledCount);
    });

    intensityBadge.textContent = localized.intensity_badge || data.severity || '';
    intensityHeadline.textContent = localized.intensity_headline || '';
    intensityNote.textContent = localized.intensity_note || '';
    damageEstimateText.textContent = localized.damage_summary || '';

    // Block C: 3-Step Cure
    const steps = localized.steps || {};
    stepDoToday.textContent = steps.do_today || data.treatment || '';
    stepHowToTreat.textContent = steps.how_to_treat || '';
    stepPreventSpread.textContent = steps.prevent_spread || '';

    if (typeof renderResultWeatherAlert === 'function') {
        renderResultWeatherAlert(data);
    }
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

        stopDiagnosisSpeech();
        resultImg.src = currentPreviewUrl;
        window.latestDetection = data;
        renderFarmerResults(data);

        const gradcamBox = document.getElementById('gradcamBox');
        const gradcamImg = document.getElementById('gradcamImg');
        if (data.gradcam_image) {
            gradcamImg.src = data.gradcam_image;
            gradcamBox.classList.remove('hidden');
        } else {
            gradcamBox.classList.add('hidden');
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

// History (Compact Searched Leaf List + Click-for-Summary Modal)
const historyList = document.getElementById('historyList');
const historySearch = document.getElementById('historySearch');
const clearHistoryBtn = document.getElementById('clearHistoryBtn');
const historyModal = document.getElementById('historyModal');
const historyModalCloseBtn = document.getElementById('historyModalCloseBtn');
const historyModalDoneBtn = document.getElementById('historyModalDoneBtn');
const historyListenBtn = document.getElementById('historyListenBtn');
let activeHistoryRecord = null;
let isHistorySpeaking = false;

const HISTORY_UI_TEXT = {
    en: {
        heading: 'Searched Leaf History',
        sub: 'Tap any past leaf check to see its full summary and cure steps',
        clear: 'Clear History',
        total: 'Total Scans',
        healthy: 'Healthy Leaves',
        diseased: 'Disease Detections',
        searchPlaceholder: 'Search past scans by crop or problem...',
        empty: 'No searched leaves found yet.',
        loadError: 'Could not load history.',
        viewSummary: 'See Leaf Summary →',
        intensityHeading: 'How Intense Was It?',
        whatHeading: 'What Happened to This Leaf',
        whyLabel: 'Why It Happens',
        signsLabel: 'What to Look For',
        cureHeading: 'How to Cure & Stop It',
        step1: 'Do Today (Immediate Care)',
        step2: 'How to Treat',
        step3: 'Prevent Spread',
        listenPlay: '▶ Listen to Summary',
        listenStop: '⏹ Stop Listening',
        closeBtn: 'Close',
    },
    hi: {
        heading: 'पिछली पत्ती जांच का इतिहास',
        sub: 'किसी भी पुरानी जांच पर दबाएं और उस पत्ती का पूरा सारांश व इलाज देखें',
        clear: 'इतिहास साफ करें',
        total: 'कुल जांच',
        healthy: 'स्वस्थ पत्तियां',
        diseased: 'रोग पहचान',
        searchPlaceholder: 'फसल या रोग के नाम से खोजें...',
        empty: 'अभी तक कोई पुरानी जांच नहीं मिली।',
        loadError: 'इतिहास लोड नहीं हो सका।',
        viewSummary: 'पूरा सारांश देखें →',
        intensityHeading: 'रोग कितना गंभीर था?',
        whatHeading: 'इस पत्ती में क्या समस्या थी',
        whyLabel: 'यह क्यों होता है',
        signsLabel: 'पहचान के लक्षण',
        cureHeading: 'इलाज और बचाव के आसान कदम',
        step1: 'आज क्या करें (तुरंत देखभाल)',
        step2: 'इलाज कैसे करें',
        step3: 'फैलाव कैसे रोकें',
        listenPlay: '▶ सारांश सुनें',
        listenStop: '⏹ बंद करें',
        closeBtn: 'बंद करें',
    },
};

function renderHistoryUI() {
    const ui = HISTORY_UI_TEXT[getResultsLangKey()];
    document.getElementById('historyHeading').textContent = ui.heading;
    document.getElementById('historySubheading').textContent = ui.sub;
    clearHistoryBtn.textContent = ui.clear;
    document.getElementById('statTotalLabel').textContent = ui.total;
    document.getElementById('statHealthyLabel').textContent = ui.healthy;
    document.getElementById('statDiseasedLabel').textContent = ui.diseased;
    historySearch.placeholder = ui.searchPlaceholder;
}

function getLocalizedCropLabel(plantName, langKey) {
    const lower = (plantName || '').toLowerCase();
    if (langKey === 'hi') {
        if (lower === 'apple') return 'सेब';
        if (lower === 'tomato') return 'टमाटर';
    }
    return plantName || 'Plant';
}

function stopHistorySpeech() {
    isHistorySpeaking = false;
    if ('speechSynthesis' in window) {
        window.speechSynthesis.cancel();
    }
    const ui = HISTORY_UI_TEXT[getResultsLangKey()];
    if (historyListenBtn) {
        historyListenBtn.textContent = ui.listenPlay;
        historyListenBtn.classList.remove('is-playing');
    }
}

function closeHistoryModal() {
    stopHistorySpeech();
    activeHistoryRecord = null;
    historyModal.classList.add('hidden');
}

function populateHistoryModal(record) {
    if (!record) return;
    activeHistoryRecord = record;
    const langKey = getResultsLangKey();
    const ui = HISTORY_UI_TEXT[langKey];
    const report = record.farmer_report || {};
    const localized = report[langKey] || {};
    const intensityMeta = report.intensity_meta || { tier: 'mild', level: 2 };
    const steps = localized.steps || {};

    document.getElementById('historyModalCrop').textContent = getLocalizedCropLabel(record.plant_name, langKey);
    document.getElementById('historyModalCause').textContent = localized.cause_tag || '';
    document.getElementById('historyModalCause').classList.toggle('hidden', !localized.cause_tag);
    document.getElementById('historyModalDate').textContent = record.created_at || '';
    document.getElementById('historyModalTitle').textContent = localized.display_name || record.disease_name || '';

    const card = document.getElementById('historyIntensityCard');
    card.classList.remove('tier-healthy', 'tier-mild', 'tier-serious', 'tier-urgent');
    card.classList.add('tier-' + (intensityMeta.tier || 'mild'));

    const segs = document.getElementById('historyIntensityMeter').querySelectorAll('.intensity-seg');
    const filled = Math.max(1, Math.min(4, Number(intensityMeta.level) || 2));
    segs.forEach((seg, idx) => seg.classList.toggle('filled', idx < filled));

    document.getElementById('historyIntensityHeading').textContent = ui.intensityHeading;
    document.getElementById('historyIntensityBadge').textContent = localized.intensity_badge || record.severity || '';
    document.getElementById('historyIntensityHeadline').textContent = localized.intensity_headline || '';
    document.getElementById('historyIntensityNote').textContent = localized.intensity_note || '';

    document.getElementById('historyWhatHeading').textContent = ui.whatHeading;
    document.getElementById('historyWhatText').textContent = localized.what_is_it || record.description || '';
    document.getElementById('historyWhyLabel').textContent = ui.whyLabel;
    document.getElementById('historyWhyText').textContent = localized.why_it_happens || '';
    document.getElementById('historySignsLabel').textContent = ui.signsLabel;
    document.getElementById('historySignsText').textContent = localized.signs_to_check || '';

    document.getElementById('historyCureHeading').textContent = ui.cureHeading;
    document.getElementById('historyStep1Label').textContent = ui.step1;
    document.getElementById('historyStep1Text').textContent = steps.do_today || record.treatment || '';
    document.getElementById('historyStep2Label').textContent = ui.step2;
    document.getElementById('historyStep2Text').textContent = steps.how_to_treat || '';
    document.getElementById('historyStep3Label').textContent = ui.step3;
    document.getElementById('historyStep3Text').textContent = steps.prevent_spread || '';

    historyListenBtn.textContent = isHistorySpeaking ? ui.listenStop : ui.listenPlay;
    historyModalDoneBtn.textContent = ui.closeBtn;
}

function openHistorySummary(recordId) {
    const record = cachedHistory.find((h) => String(h.id) === String(recordId));
    if (!record) return;
    stopHistorySpeech();
    populateHistoryModal(record);
    historyModal.classList.remove('hidden');
}

historyModalCloseBtn.addEventListener('click', closeHistoryModal);
historyModalDoneBtn.addEventListener('click', closeHistoryModal);
historyModal.addEventListener('click', (e) => {
    if (e.target === historyModal) closeHistoryModal();
});

historyListenBtn.addEventListener('click', () => {
    if (!activeHistoryRecord) return;
    if (isHistorySpeaking) {
        stopHistorySpeech();
        return;
    }
    const langKey = getResultsLangKey();
    const ui = HISTORY_UI_TEXT[langKey];
    const localized = activeHistoryRecord.farmer_report && activeHistoryRecord.farmer_report[langKey];
    const summary = (localized && localized.spoken_summary)
        || `${activeHistoryRecord.disease_name}. ${activeHistoryRecord.description || ''} ${activeHistoryRecord.treatment || ''}`;

    if (!('speechSynthesis' in window)) {
        alert('Text-to-speech is not supported in this browser.');
        return;
    }
    stopDiagnosisSpeech();
    isHistorySpeaking = true;
    historyListenBtn.textContent = ui.listenStop;
    historyListenBtn.classList.add('is-playing');

    const utter = buildUtterance(summary, langKey === 'hi' ? 'hi-IN' : (langSelect.value || 'en-US'));
    utter.onend = () => stopHistorySpeech();
    utter.onerror = () => stopHistorySpeech();
    window.speechSynthesis.speak(utter);
});

async function loadHistory() {
    if (!currentUser) return;
    renderHistoryUI();
    try {
        const res = await fetch('/api/history');
        const data = await res.json();
        cachedHistory = data.history || [];
        renderHistory(historySearch.value);
    } catch (err) {
        const ui = HISTORY_UI_TEXT[getResultsLangKey()];
        historyList.innerHTML = `<p style="color: var(--text-muted);">${escapeWeatherHtml(ui.loadError)}</p>`;
    }
}

function renderHistory(filter = '') {
    renderHistoryUI();
    const langKey = getResultsLangKey();
    const ui = HISTORY_UI_TEXT[langKey];

    const total = cachedHistory.length;
    const healthy = cachedHistory.filter((h) => h.severity === 'None' || h.disease_name.toLowerCase().includes('healthy')).length;
    const diseased = total - healthy;
    document.getElementById('statTotal').textContent = total;
    document.getElementById('statHealthy').textContent = healthy;
    document.getElementById('statDiseased').textContent = diseased;

    const q = filter.trim().toLowerCase();
    const items = cachedHistory.filter((h) => {
        const localized = h.farmer_report && h.farmer_report[langKey];
        const localizedTitle = (localized && localized.display_name) || '';
        return (
            h.disease_name.toLowerCase().includes(q) ||
            h.plant_name.toLowerCase().includes(q) ||
            localizedTitle.toLowerCase().includes(q)
        );
    });

    if (items.length === 0) {
        historyList.innerHTML = `<p style="color: var(--text-muted);">${escapeWeatherHtml(ui.empty)}</p>`;
        return;
    }

    historyList.innerHTML = items
        .map((h) => {
            const report = h.farmer_report || {};
            const localized = report[langKey] || {};
            const tier = (report.intensity_meta && report.intensity_meta.tier) || 'mild';
            const title = localized.display_name || h.disease_name;
            const badge = localized.intensity_badge || (h.severity === 'None' ? 'Healthy' : h.severity);
            const cropLabel = getLocalizedCropLabel(h.plant_name, langKey);
            return `
        <div class="card history-card history-card-clickable" data-history-id="${h.id}" role="button" tabindex="0">
            <div>
                <div class="history-card-top">
                    <span class="crop-tag">${escapeWeatherHtml(cropLabel)}</span>
                    <span class="history-date">${escapeWeatherHtml(h.created_at)}</span>
                </div>
                <h3>${escapeWeatherHtml(title)}</h3>
            </div>
            <div class="history-card-footer">
                <span class="outlook-tier-dot tier-${escapeWeatherHtml(tier === 'healthy' ? 'low' : tier === 'urgent' ? 'high' : tier === 'serious' ? 'pest' : 'moderate')}">${escapeWeatherHtml(badge)}</span>
                <span class="history-view-link">${escapeWeatherHtml(ui.viewSummary)}</span>
            </div>
        </div>`;
        })
        .join('');

    historyList.querySelectorAll('.history-card-clickable').forEach((card) => {
        const openHandler = () => openHistorySummary(card.dataset.historyId);
        card.addEventListener('click', openHandler);
        card.addEventListener('keydown', (e) => {
            if (e.key === 'Enter' || e.key === ' ') {
                e.preventDefault();
                openHandler();
            }
        });
    });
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
        cachedHistory = records;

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
        const langKey = getResultsLangKey();
        const recentEl = document.getElementById('profileRecentList');
        if (records.length === 0) {
            recentEl.innerHTML = '<p style="color: var(--text-muted); font-size: 0.9rem;">No scans yet. Upload a leaf image to get started.</p>';
        } else {
            recentEl.innerHTML = records.slice(0, 5).map((r) => {
                const localized = (r.farmer_report && r.farmer_report[langKey]) || {};
                const title = localized.display_name || r.disease_name;
                const badge = localized.intensity_badge || (r.severity === 'None' ? 'Healthy' : r.severity);
                return `
                <div class="activity-item" data-history-id="${r.id}" style="cursor: pointer;">
                    <div>
                        <div class="activity-title">${escapeWeatherHtml(title)}</div>
                        <div class="activity-meta">${escapeWeatherHtml(r.created_at)}</div>
                    </div>
                    <span class="crop-tag">${escapeWeatherHtml(badge)}</span>
                </div>`;
            }).join('');

            recentEl.querySelectorAll('.activity-item[data-history-id]').forEach((item) => {
                item.addEventListener('click', () => openHistorySummary(item.dataset.historyId));
            });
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
    stopDiagnosisSpeech();
    stopHistorySpeech();
    if (window.latestDetection) {
        renderFarmerResults(window.latestDetection);
    }
    if (typeof renderWeatherCardUI === 'function') {
        renderWeatherCardUI();
    }
    if (window.latestWeather && typeof renderWeatherRisk === 'function') {
        renderWeatherRisk(window.latestWeather);
    }
    if (typeof renderHistory === 'function') {
        renderHistory(historySearch.value);
    }
    if (activeHistoryRecord) {
        populateHistoryModal(activeHistoryRecord);
    }
});

// Natural Voice Picker & Speech Synthesis Controls
const listenDiagnosisBtn = document.getElementById('listenDiagnosisBtn');
const stopDiagnosisBtn = document.getElementById('stopDiagnosisBtn');
let cachedVoices = [];

function refreshVoices() {
    if ('speechSynthesis' in window) {
        cachedVoices = window.speechSynthesis.getVoices() || [];
    }
}
if ('speechSynthesis' in window) {
    refreshVoices();
    window.speechSynthesis.onvoiceschanged = refreshVoices;
}

function pickBestVoice(targetLang) {
    const voices = cachedVoices.length ? cachedVoices : (window.speechSynthesis.getVoices() || []);
    if (!voices.length) return null;

    const langPrefix = targetLang.toLowerCase().split('-')[0];
    const matching = voices.filter((v) => v.lang && v.lang.toLowerCase().startsWith(langPrefix));
    if (!matching.length) return null;

    const scoreVoice = (v) => {
        const name = (v.name || '').toLowerCase();
        const lang = (v.lang || '').toLowerCase();
        let score = 0;
        if (/natural|neural|online/.test(name)) score += 120;
        if (/google/.test(name)) score += 90;
        if (/microsoft|samantha|karen|daniel|moira|rishi|lekha|swara|madhur|neerja|heera|kalpana/.test(name)) score += 60;
        if (!v.localService) score += 25;
        if (lang === targetLang.toLowerCase()) score += 20;
        if (langPrefix === 'en' && lang === 'en-in') score += 15;
        if (/espeak|mbrola/.test(name)) score -= 80;
        return score;
    };

    return matching.slice().sort((a, b) => scoreVoice(b) - scoreVoice(a))[0];
}

function buildUtterance(text, targetLang) {
    const utter = new SpeechSynthesisUtterance(text);
    utter.lang = targetLang;
    utter.rate = 0.94;
    utter.pitch = 1.0;
    const voice = pickBestVoice(targetLang);
    if (voice) utter.voice = voice;
    return utter;
}

const diagnosisSpeech = {
    status: 'idle', // 'idle' | 'playing' | 'paused'
    sentences: [],
    index: 0,
    generation: 0,
    lang: 'en-US',
};

function updateSpeechControlsUI() {
    const ui = RESULTS_UI_TEXT[getResultsLangKey()];
    listenDiagnosisBtn.classList.remove('is-playing', 'is-paused');

    if (diagnosisSpeech.status === 'playing') {
        listenDiagnosisBtn.textContent = ui.listenPause;
        listenDiagnosisBtn.classList.add('is-playing');
        stopDiagnosisBtn.textContent = ui.listenStop;
        stopDiagnosisBtn.classList.remove('hidden');
    } else if (diagnosisSpeech.status === 'paused') {
        listenDiagnosisBtn.textContent = ui.listenResume;
        listenDiagnosisBtn.classList.add('is-paused');
        stopDiagnosisBtn.textContent = ui.listenStop;
        stopDiagnosisBtn.classList.remove('hidden');
    } else {
        listenDiagnosisBtn.textContent = ui.listenPlay;
        stopDiagnosisBtn.classList.add('hidden');
    }
}

function splitSummarySentences(text) {
    return (text || '')
        .split(/(?<=[.!?।])\s+/)
        .map((s) => s.trim())
        .filter(Boolean);
}

function speakNextDiagnosisSentence() {
    if (diagnosisSpeech.status !== 'playing') return;
    if (diagnosisSpeech.index >= diagnosisSpeech.sentences.length) {
        stopDiagnosisSpeech();
        return;
    }

    const gen = diagnosisSpeech.generation;
    const sentence = diagnosisSpeech.sentences[diagnosisSpeech.index];
    const utter = buildUtterance(sentence, diagnosisSpeech.lang);

    utter.onend = () => {
        if (gen !== diagnosisSpeech.generation || diagnosisSpeech.status !== 'playing') return;
        diagnosisSpeech.index += 1;
        speakNextDiagnosisSentence();
    };
    utter.onerror = () => {
        if (gen !== diagnosisSpeech.generation || diagnosisSpeech.status !== 'playing') return;
        stopDiagnosisSpeech();
    };

    window.speechSynthesis.speak(utter);
}

function pauseDiagnosisSpeech() {
    if (diagnosisSpeech.status !== 'playing') return;
    diagnosisSpeech.generation += 1;
    diagnosisSpeech.status = 'paused';
    if ('speechSynthesis' in window) {
        window.speechSynthesis.cancel();
    }
    updateSpeechControlsUI();
}

function resumeDiagnosisSpeech() {
    if (diagnosisSpeech.status !== 'paused') return;
    diagnosisSpeech.generation += 1;
    diagnosisSpeech.status = 'playing';
    updateSpeechControlsUI();
    speakNextDiagnosisSentence();
}

function stopDiagnosisSpeech() {
    diagnosisSpeech.generation += 1;
    diagnosisSpeech.status = 'idle';
    diagnosisSpeech.sentences = [];
    diagnosisSpeech.index = 0;
    if ('speechSynthesis' in window) {
        window.speechSynthesis.cancel();
    }
    updateSpeechControlsUI();
}

function getDiagnosisSpokenSummary(d, langKey) {
    const localized = d.farmer_report && d.farmer_report[langKey];
    if (localized && localized.spoken_summary) {
        return localized.spoken_summary;
    }
    if (localized) {
        const step1 = (localized.steps && localized.steps.do_today) || '';
        return `${localized.display_name}. ${localized.intensity_headline || ''} ${step1}`.trim();
    }
    return `${d.display_name}. ${d.description || ''} ${d.treatment || ''}`.trim();
}

// Speech Synthesis Helper for Chat Widget
function speakText(text) {
    if (!('speechSynthesis' in window)) {
        alert('Text-to-speech is not supported in this browser.');
        return;
    }
    stopDiagnosisSpeech();
    const selectedLang = langSelect.value || 'en-US';
    if (!selectedLang.startsWith('hi')) {
        window.speechSynthesis.speak(buildUtterance(text, selectedLang));
        return;
    }

    // Split into Devanagari vs Latin/English segments for mixed chat replies
    const segments = text.match(/[\u0900-\u097F\u0964\s0-9.,?!:;-]+|[A-Za-z0-9.,?!:;'"()%\s-]+/g) || [text];
    segments.forEach((seg) => {
        const trimmed = seg.trim();
        if (!trimmed) return;
        const hasHindi = /[\u0900-\u097F]/.test(trimmed);
        window.speechSynthesis.speak(buildUtterance(trimmed, hasHindi ? 'hi-IN' : 'en-US'));
    });
}

// Play / Pause & Stop Summary Controls
listenDiagnosisBtn.addEventListener('click', () => {
    if (!('speechSynthesis' in window)) {
        alert('Text-to-speech is not supported in this browser.');
        return;
    }
    const d = window.latestDetection;
    if (!d) return;

    if (diagnosisSpeech.status === 'playing') {
        pauseDiagnosisSpeech();
        return;
    }
    if (diagnosisSpeech.status === 'paused') {
        resumeDiagnosisSpeech();
        return;
    }

    const langKey = getResultsLangKey();
    const summaryText = getDiagnosisSpokenSummary(d, langKey);
    const sentences = splitSummarySentences(summaryText);
    if (!sentences.length) return;

    window.speechSynthesis.cancel();
    diagnosisSpeech.generation += 1;
    diagnosisSpeech.status = 'playing';
    diagnosisSpeech.sentences = sentences;
    diagnosisSpeech.index = 0;
    diagnosisSpeech.lang = langKey === 'hi' ? 'hi-IN' : (langSelect.value || 'en-US');
    updateSpeechControlsUI();
    speakNextDiagnosisSentence();
});

stopDiagnosisBtn.addEventListener('click', stopDiagnosisSpeech);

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

// Weather-Based Disease Risk Alerts (Open-Meteo Live API + 3-Day Outlook + GPS/Search)
const weatherCitySelect = document.getElementById('weatherCitySelect');
const weatherRiskBody = document.getElementById('weatherRiskBody');
const useMyLocationBtn = document.getElementById('useMyLocationBtn');
const weatherSearchForm = document.getElementById('weatherSearchForm');
const weatherSearchInput = document.getElementById('weatherSearchInput');
const weatherSearchStatus = document.getElementById('weatherSearchStatus');
const weatherLocationLabel = document.getElementById('weatherLocationLabel');

const WEATHER_UI_TEXT = {
    en: {
        title: 'Weather-Based Disease Risk Alerts',
        sub: 'Live weather check for Apple and Tomato diseases in your area',
        useGps: '📍 Use Current Location',
        searchPlaceholder: 'Search city or town...',
        searchBtn: 'Search',
        tempLabel: 'Current Temperature',
        humLabel: 'Humidity · Rain',
        rainWord: 'Rain',
        watchTitle: 'Likely Diseases to Watch For Today (tap to check symptoms)',
        noWatch: 'No major weather-triggered disease outbreak expected today.',
        outlookTitle: '3-Day Disease Outlook',
        gpsLabel: 'Current Location',
        gpsFinding: 'Detecting your current location...',
        gpsDenied: 'Location permission denied. Please allow location in your browser, or search your town.',
        gpsUnavailable: 'GPS signal unavailable — using your network city instead.',
        gpsTimeout: 'GPS took too long — using your network city instead.',
        gpsUnsupported: 'GPS not supported — using your network city instead.',
        searching: 'Searching location...',
        notFound: 'Could not find that city or town. Try another nearby town name.',
        offline: 'Live weather data unavailable offline.',
        tierShort: { high: 'High', moderate: 'Moderate', pest: 'Pest Watch', low: 'Low' },
    },
    hi: {
        title: 'मौसम के अनुसार रोग चेतावनी',
        sub: 'आपके क्षेत्र के मौसम के हिसाब से सेब और टमाटर के रोगों का ताजा अलर्ट',
        useGps: '📍 मेरी वर्तमान लोकेशन',
        searchPlaceholder: 'शहर या कस्बा खोजें...',
        searchBtn: 'खोजें',
        tempLabel: 'वर्तमान तापमान',
        humLabel: 'नमी · बारिश',
        rainWord: 'बारिश',
        watchTitle: 'आज किन रोगों पर ध्यान दें (लक्षण देखने के लिए दबाएं)',
        noWatch: 'आज के मौसम में किसी बड़े रोग के तेजी से फैलने की आशंका कम है।',
        outlookTitle: 'अगले 3 दिनों का रोग पूर्वानुमान',
        gpsLabel: 'वर्तमान लोकेशन',
        gpsFinding: 'आपकी वर्तमान लोकेशन खोजी जा रही है...',
        gpsDenied: 'लोकेशन की अनुमति नहीं मिली। कृपया ब्राउज़र में लोकेशन अनुमति दें या शहर खोजें।',
        gpsUnavailable: 'GPS सिग्नल उपलब्ध नहीं है — नेटवर्क के आधार पर आपका शहर दिखाया जा रहा है।',
        gpsTimeout: 'GPS में समय लग गया — नेटवर्क के आधार पर आपका शहर दिखाया जा रहा है।',
        gpsUnsupported: 'इस ब्राउज़र में GPS उपलब्ध नहीं है — नेटवर्क के आधार पर आपका शहर दिखाया जा रहा है।',
        searching: 'स्थान खोजा जा रहा है...',
        notFound: 'यह शहर या कस्बा नहीं मिला। कृपया पास के शहर का नाम लिखें।',
        offline: 'इंटरनेट न होने से मौसम जानकारी उपलब्ध नहीं है।',
        tierShort: { high: 'तेज खतरा', moderate: 'मध्यम', pest: 'कीट सतर्कता', low: 'कम' },
    },
};

let activeWeatherLocation = {
    lat: '28.61',
    lon: '77.20',
    label: 'New Delhi',
    isGps: false,
};

function escapeWeatherHtml(str) {
    return String(str || '').replace(/[&<>"']/g, (ch) => ({
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#39;',
    }[ch]));
}

function renderWeatherCardUI() {
    const langKey = getResultsLangKey();
    const ui = WEATHER_UI_TEXT[langKey];
    document.getElementById('weatherCardTitle').textContent = ui.title;
    document.getElementById('weatherCardSub').textContent = ui.sub;
    useMyLocationBtn.textContent = ui.useGps;
    weatherSearchInput.placeholder = ui.searchPlaceholder;
    document.getElementById('weatherSearchBtn').textContent = ui.searchBtn;
    const displayLabel = activeWeatherLocation.label || (activeWeatherLocation.isGps ? ui.gpsLabel : 'New Delhi');
    weatherLocationLabel.textContent = displayLabel;

    const customOpt = weatherCitySelect.querySelector('option[data-custom="true"]');
    if (customOpt && activeWeatherLocation.isGps && !activeWeatherLocation.resolved) {
        customOpt.textContent = `📍 ${ui.gpsLabel} (${activeWeatherLocation.lat}, ${activeWeatherLocation.lon})`;
    }
}

function syncWeatherDropdown(lat, lon, label, isGps = false) {
    const numLat = Number(lat);
    const numLon = Number(lon);
    const existingCustom = weatherCitySelect.querySelector('option[data-custom="true"]');
    if (existingCustom) existingCustom.remove();

    // Check if coordinates closely match a preset option
    let matchedPreset = null;
    for (const opt of weatherCitySelect.options) {
        const [oLat, oLon] = opt.value.split(',').map(Number);
        if (Math.abs(oLat - numLat) <= 0.12 && Math.abs(oLon - numLon) <= 0.12) {
            matchedPreset = opt;
            break;
        }
    }

    if (matchedPreset && !isGps) {
        weatherCitySelect.value = matchedPreset.value;
        return matchedPreset.text;
    }

    const opt = document.createElement('option');
    opt.dataset.custom = 'true';
    opt.value = `${numLat.toFixed(4)},${numLon.toFixed(4)}`;
    const prefix = isGps ? '📍 ' : '🔍 ';
    opt.textContent = matchedPreset && isGps
        ? `📍 ${matchedPreset.text}`
        : `${prefix}${label}`;
    weatherCitySelect.insertBefore(opt, weatherCitySelect.firstChild);
    weatherCitySelect.value = opt.value;

    if (matchedPreset && isGps) {
        return matchedPreset.text;
    }
    return label;
}

function setWeatherStatus(msg) {
    if (!msg) {
        weatherSearchStatus.classList.add('hidden');
        weatherSearchStatus.textContent = '';
    } else {
        weatherSearchStatus.textContent = msg;
        weatherSearchStatus.classList.remove('hidden');
    }
}

function renderWeatherRisk(data) {
    if (!data) return;
    const langKey = getResultsLangKey();
    const ui = WEATHER_UI_TEXT[langKey];
    const localized = data[langKey] || { risk: data.risk, note: data.note };
    const tier = data.tier || 'low';
    const diseases = Array.isArray(data.favored_diseases) ? data.favored_diseases : [];
    const forecast = Array.isArray(data.forecast) ? data.forecast : [];

    const watchHtml = diseases.length > 0
        ? `<div class="weather-disease-pills">${diseases.map((d) => {
            const crop = langKey === 'hi' ? d.crop_hi : d.crop_en;
            const name = langKey === 'hi' ? d.name_hi : d.name_en;
            return `<button type="button" class="weather-disease-pill" data-guide="${escapeWeatherHtml(d.guide_name)}"><span class="pill-crop">${escapeWeatherHtml(crop)}</span><span>${escapeWeatherHtml(name)}</span></button>`;
        }).join('')}</div>`
        : `<p style="color: var(--text-muted); font-size: 0.86rem; margin: 0;">${escapeWeatherHtml(ui.noWatch)}</p>`;

    const forecastHtml = forecast.length > 0
        ? `<div class="weather-outlook-box">
            <div class="weather-section-label">${escapeWeatherHtml(ui.outlookTitle)}</div>
            <div class="weather-outlook-grid">
                ${forecast.map((day) => {
                    const dayName = langKey === 'hi' ? day.day_hi : day.day_en;
                    const dayRisk = ui.tierShort[day.tier] || (langKey === 'hi' ? day.risk_hi : day.risk_en);
                    return `
                    <div class="outlook-day-card">
                        <div class="outlook-day-head">
                            <span class="outlook-day-name">${escapeWeatherHtml(dayName)}</span>
                            <span class="outlook-tier-dot tier-${escapeWeatherHtml(day.tier)}">${escapeWeatherHtml(dayRisk)}</span>
                        </div>
                        <div class="outlook-day-meta">
                            ${day.temp_min}°–${day.temp_max}°C · ${day.humidity_max}% · ${escapeWeatherHtml(ui.rainWord)}: ${day.rain_mm} mm
                        </div>
                    </div>`;
                }).join('')}
            </div>
        </div>`
        : '';

    weatherRiskBody.innerHTML = `
        <div class="weather-metrics-grid">
            <div class="weather-metric">
                <strong>${data.temperature}°C</strong>
                <span>${escapeWeatherHtml(ui.tempLabel)}</span>
            </div>
            <div class="weather-metric">
                <strong>${data.humidity}% · ${data.precipitation ?? 0} mm</strong>
                <span>${escapeWeatherHtml(ui.humLabel)}</span>
            </div>
            <div class="weather-metric weather-metric-risk tier-${escapeWeatherHtml(tier)}">
                <strong>${escapeWeatherHtml(localized.risk)}</strong>
                <span>${escapeWeatherHtml(localized.note)}</span>
            </div>
        </div>
        <div class="weather-watch-box">
            <div class="weather-section-label">${escapeWeatherHtml(ui.watchTitle)}</div>
            ${watchHtml}
        </div>
        ${forecastHtml}
    `;

    weatherRiskBody.querySelectorAll('.weather-disease-pill').forEach((btn) => {
        btn.addEventListener('click', () => {
            const guideName = btn.dataset.guide;
            const idx = DISEASES.findIndex((d) => d.name === guideName);
            if (idx >= 0) {
                openDiseaseModal(idx);
            } else {
                switchView('detect');
            }
        });
    });

    if (window.latestDetection && typeof renderResultWeatherAlert === 'function') {
        renderResultWeatherAlert(window.latestDetection);
    }
}

function renderResultWeatherAlert(scanData) {
    const alertBox = document.getElementById('resultWeatherAlert');
    const titleEl = document.getElementById('resultWeatherTitle');
    const bodyEl = document.getElementById('resultWeatherBody');
    const iconEl = document.getElementById('resultWeatherIcon');
    if (!alertBox || !scanData || !window.latestWeather) {
        if (alertBox) alertBox.classList.add('hidden');
        return;
    }

    const w = window.latestWeather;
    const langKey = getResultsLangKey();
    const ui = WEATHER_UI_TEXT[langKey];
    const locName = activeWeatherLocation.label || (activeWeatherLocation.isGps ? ui.gpsLabel : 'New Delhi');
    const className = scanData.class_name || '';
    const isHealthy = className.toLowerCase().includes('healthy');
    const favored = Array.isArray(w.favored_classes) ? w.favored_classes : [];
    const weatherMatchesDisease = favored.includes(className);

    alertBox.classList.remove('tier-high', 'tier-moderate', 'tier-pest', 'tier-low');

    if (weatherMatchesDisease) {
        alertBox.classList.add('tier-' + (w.tier || 'moderate'));
        iconEl.textContent = w.tier === 'pest' ? '☀️' : '🌧️';
        if (langKey === 'hi') {
            titleEl.textContent = `मौसम चेतावनी (${locName}): यह मौसम इस रोग को तेजी से फैला सकता है`;
            bodyEl.textContent = `अभी का मौसम (${w.temperature}°C, ${w.humidity}% नमी) इस समस्या को बढ़ने में मदद करता है। ऊपर बताए गए कदम आज ही शुरू करें और पास के पौधों की जांच करें।`;
        } else {
            titleEl.textContent = `Weather Alert for Your Scan (${locName}): Today's weather favors faster spread`;
            bodyEl.textContent = `Current conditions (${w.temperature}°C, ${w.humidity}% humidity) help this problem spread more quickly. Follow the care steps below early and check nearby plants.`;
        }
        alertBox.classList.remove('hidden');
    } else if (isHealthy && (w.tier === 'high' || w.tier === 'pest')) {
        alertBox.classList.add('tier-' + w.tier);
        iconEl.textContent = w.tier === 'pest' ? '☀️' : '🌦️';
        if (langKey === 'hi') {
            titleEl.textContent = `मौसम सावधानी (${locName}): पत्ती स्वस्थ है, लेकिन मौसम जोखिम भरा है`;
            bodyEl.textContent = `आज के मौसम (${w.temperature}°C, ${w.humidity}% नमी) में ${w.hi ? w.hi.risk : ''} की स्थिति बन रही है। फसल को सुरक्षित रखने के लिए अगले कुछ दिन पत्तियों पर नजर रखें।`;
        } else {
            titleEl.textContent = `Preventive Weather Heads-Up (${locName}): Leaf is healthy, but watch the weather`;
            bodyEl.textContent = `Today's weather (${w.temperature}°C, ${w.humidity}% humidity) shows ${w.en ? w.en.risk : w.risk}. Keep checking lower leaves over the next few days to catch early spots.`;
        }
        alertBox.classList.remove('hidden');
    } else {
        alertBox.classList.add('hidden');
    }
}

async function resolveGpsPlaceName(lat, lon) {
    try {
        const res = await fetch(`/api/weather/reverse?lat=${encodeURIComponent(lat)}&lon=${encodeURIComponent(lon)}`);
        const data = await res.json();
        if (!res.ok || !data.label) return;
        // Only apply if user is still on this GPS coordinate
        if (!activeWeatherLocation.isGps || activeWeatherLocation.lat !== String(lat) || activeWeatherLocation.lon !== String(lon)) {
            return;
        }
        activeWeatherLocation.label = data.label;
        activeWeatherLocation.resolved = true;
        const customOpt = weatherCitySelect.querySelector('option[data-custom="true"]');
        if (customOpt) {
            customOpt.textContent = `📍 ${data.label}`;
        }
        renderWeatherCardUI();
        if (window.latestDetection) {
            renderResultWeatherAlert(window.latestDetection);
        }
    } catch (err) {
        // Keep coordinate fallback silently
    }
}

async function fetchWeatherForCoords(lat, lon, label, isGps = false, syncDropdown = true, skipReverse = false) {
    const cleanLat = Number(lat).toFixed(4);
    const cleanLon = Number(lon).toFixed(4);
    let effectiveLabel = label;
    if (syncDropdown) {
        effectiveLabel = syncWeatherDropdown(cleanLat, cleanLon, label, isGps);
    }

    activeWeatherLocation = {
        lat: cleanLat,
        lon: cleanLon,
        label: effectiveLabel,
        isGps,
        resolved: !isGps || skipReverse,
    };
    renderWeatherCardUI();
    const langKey = getResultsLangKey();
    const ui = WEATHER_UI_TEXT[langKey];

    try {
        const res = await fetch(`/api/weather?lat=${encodeURIComponent(cleanLat)}&lon=${encodeURIComponent(cleanLon)}`);
        const data = await res.json();
        if (!res.ok || data.error) throw new Error(data.error || 'Weather error');
        window.latestWeather = data;
        setWeatherStatus('');
        renderWeatherRisk(data);
        if (isGps && !skipReverse) {
            resolveGpsPlaceName(cleanLat, cleanLon);
        }
    } catch (err) {
        weatherRiskBody.innerHTML = `<p style="color: var(--text-muted); font-size: 0.9rem;">${escapeWeatherHtml(ui.offline)}</p>`;
    }
}

async function loadWeatherRisk() {
    const selectedOpt = weatherCitySelect.options[weatherCitySelect.selectedIndex];
    if (selectedOpt && !selectedOpt.dataset.custom) {
        const oldCustom = weatherCitySelect.querySelector('option[data-custom="true"]');
        if (oldCustom) oldCustom.remove();
    }
    const [lat, lon] = (weatherCitySelect.value || '28.61,77.20').split(',');
    const rawLabel = selectedOpt ? selectedOpt.text : 'New Delhi';
    const cleanLabel = rawLabel.replace(/^(📍|🔍)\s*/, '');
    await fetchWeatherForCoords(lat, lon, cleanLabel, Boolean(selectedOpt && selectedOpt.dataset.custom && rawLabel.startsWith('📍')), false);
}

weatherCitySelect.addEventListener('change', loadWeatherRisk);

async function detectLocationViaIp(statusMsg = '') {
    try {
        const res = await fetch('/api/weather/ip-location');
        const data = await res.json();
        if (!res.ok || data.lat == null || data.lon == null) return false;
        await fetchWeatherForCoords(data.lat, data.lon, data.label || 'Current Location', true, true, true);
        if (statusMsg) setWeatherStatus(statusMsg);
        return true;
    } catch (err) {
        return false;
    }
}

useMyLocationBtn.addEventListener('click', async () => {
    const ui = WEATHER_UI_TEXT[getResultsLangKey()];
    if (!navigator.geolocation) {
        const ok = await detectLocationViaIp(ui.gpsUnsupported);
        if (!ok) setWeatherStatus(ui.offline);
        return;
    }
    useMyLocationBtn.disabled = true;
    setWeatherStatus(ui.gpsFinding);
    navigator.geolocation.getCurrentPosition(
        (pos) => {
            useMyLocationBtn.disabled = false;
            const lat = pos.coords.latitude.toFixed(4);
            const lon = pos.coords.longitude.toFixed(4);
            fetchWeatherForCoords(lat, lon, `${ui.gpsLabel} (${lat}, ${lon})`, true, true);
        },
        async (err) => {
            useMyLocationBtn.disabled = false;
            if (err && err.code === 1) {
                setWeatherStatus(ui.gpsDenied);
                return;
            }
            const fallbackMsg = err && err.code === 3 ? ui.gpsTimeout : ui.gpsUnavailable;
            const ok = await detectLocationViaIp(fallbackMsg);
            if (!ok) setWeatherStatus(fallbackMsg);
        },
        { enableHighAccuracy: true, timeout: 10000, maximumAge: 0 }
    );
});

weatherSearchForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const query = weatherSearchInput.value.trim();
    const ui = WEATHER_UI_TEXT[getResultsLangKey()];
    if (query.length < 2) {
        setWeatherStatus(ui.notFound);
        return;
    }
    setWeatherStatus(ui.searching);
    try {
        const res = await fetch(`/api/weather/search?q=${encodeURIComponent(query)}`);
        const data = await res.json();
        if (!res.ok || !Array.isArray(data.results) || data.results.length === 0) {
            setWeatherStatus(ui.notFound);
            return;
        }
        const top = data.results[0];
        await fetchWeatherForCoords(top.lat, top.lon, top.label || top.name, false, true);
    } catch (err) {
        setWeatherStatus(ui.offline);
    }
});

async function initWeatherLocation() {
    renderWeatherCardUI();
    const ok = await detectLocationViaIp();
    if (!ok) {
        await loadWeatherRisk();
    }
}

initWeatherLocation();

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
