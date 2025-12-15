/**
 * APK Guard - Main JavaScript
 * Handles file upload, API communication, and UI updates
 */

// API Configuration
const API_BASE_URL = 'http://localhost:8000/api';

// State Management
let currentAnalysisId = null;
let currentSection = null;

// DOM Elements
const fileInput = document.getElementById('apk-file-input');
const fileLabel = document.getElementById('file-label');
const uploadBtn = document.getElementById('upload-btn');
const uploadStatus = document.getElementById('upload-status');
const uploadSection = document.getElementById('upload-section');
const dashboardSection = document.getElementById('dashboard-section');
const summaryContent = document.getElementById('summary-content');
const resultsSection = document.getElementById('results-section');
const analysisButtons = document.querySelectorAll('.analysis-btn');
const newAnalysisBtn = document.getElementById('new-analysis-btn');

// ===================================
// File Upload Handling
// ===================================

fileInput.addEventListener('change', (e) => {
    const file = e.target.files[0];

    if (file) {
        // Update label
        const fileText = fileLabel.querySelector('.file-text');
        fileText.textContent = file.name;
        fileLabel.classList.add('has-file');

        // Enable upload button
        uploadBtn.disabled = false;
    } else {
        resetFileInput();
    }
});

function resetFileInput() {
    const fileText = fileLabel.querySelector('.file-text');
    fileText.textContent = 'Choose APK File';
    fileLabel.classList.remove('has-file');
    uploadBtn.disabled = true;
}

// ===================================
// Upload and Analysis
// ===================================

uploadBtn.addEventListener('click', async () => {
    const file = fileInput.files[0];

    if (!file) {
        showStatus('Please select an APK file', 'error');
        return;
    }

    // Validate file extension
    if (!file.name.endsWith('.apk')) {
        showStatus('Invalid file type. Please select an APK file.', 'error');
        return;
    }

    // Disable button during upload
    uploadBtn.disabled = true;
    showStatus('Uploading and analyzing APK...', 'loading');

    try {
        // Create form data
        const formData = new FormData();
        formData.append('file', file);

        // Upload and analyze
        const response = await fetch(`${API_BASE_URL}/apk/analyze`, {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Upload failed');
        }

        const data = await response.json();

        // Store analysis ID
        currentAnalysisId = data.analysis_id;

        // Show success
        showStatus('Analysis completed successfully!', 'success');

        // Display dashboard
        setTimeout(() => {
            displayDashboard(data.summary);
        }, 1000);

    } catch (error) {
        showStatus(`Error: ${error.message}`, 'error');
        uploadBtn.disabled = false;
    }
});

// ===================================
// Display Dashboard
// ===================================

function displayDashboard(summary) {
    // Hide upload section
    uploadSection.style.display = 'none';

    // Show dashboard
    dashboardSection.style.display = 'block';

    // Populate summary
    summaryContent.innerHTML = `
        <div class="summary-item">
            <div class="summary-item-label">App Name</div>
            <div class="summary-item-value">${summary.app_name}</div>
        </div>
        <div class="summary-item">
            <div class="summary-item-label">Package</div>
            <div class="summary-item-value">${truncateText(summary.package_name, 20)}</div>
        </div>
        <div class="summary-item">
            <div class="summary-item-label">Version</div>
            <div class="summary-item-value">${summary.version}</div>
        </div>
        <div class="summary-item">
            <div class="summary-item-label">Permissions</div>
            <div class="summary-item-value">${summary.total_permissions}</div>
        </div>
        <div class="summary-item">
            <div class="summary-item-label">Dangerous</div>
            <div class="summary-item-value">${summary.dangerous_permissions}</div>
        </div>
        <div class="summary-item">
            <div class="summary-item-label">Classes</div>
            <div class="summary-item-value">${summary.total_classes}</div>
        </div>
    `;

    // Clear results
    resultsSection.innerHTML = '<p class="results-loading">Select an analysis section above</p>';
}

// ===================================
// Analysis Section Buttons
// ===================================

analysisButtons.forEach(btn => {
    btn.addEventListener('click', async () => {
        const section = btn.dataset.section;

        // Update active state
        analysisButtons.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');

        // Load section data
        await loadSectionData(section);
    });
});

// ===================================
// Load Section Data
// ===================================

async function loadSectionData(section) {
    currentSection = section;

    // Show loading
    resultsSection.innerHTML = `
        <div class="results-loading">
            <div class="spinner"></div>
            <p style="margin-top: 1rem;">Loading ${section} data...</p>
        </div>
    `;

    try {
        const response = await fetch(`${API_BASE_URL}/apk/${currentAnalysisId}/${section}`);

        if (!response.ok) {
            throw new Error('Failed to load data');
        }

        const data = await response.json();

        // Display data based on section
        displaySectionData(section, data);

    } catch (error) {
        resultsSection.innerHTML = `
            <div class="results-error">
                Error loading ${section} data: ${error.message}
            </div>
        `;
    }
}

// ===================================
// Display Section Data
// ===================================

function displaySectionData(section, data) {
    let html = '';

    switch (section) {
        case 'info':
            html = renderInfo(data);
            break;
        case 'permissions':
            html = renderPermissions(data);
            break;
        case 'code':
            html = renderCode(data);
            break;
        case 'strings':
            html = renderStrings(data);
            break;
        case 'keys':
            html = renderKeys(data);
            break;
        case 'resources':
            html = renderResources(data);
            break;
        case 'certificate':
            html = renderCertificate(data);
            break;
    }

    resultsSection.innerHTML = html;
}

// ===================================
// Render Functions
// ===================================

function renderInfo(data) {
    return `
        <h3 class="results-title">📱 Application Information</h3>
        <div class="info-grid">
            <div class="info-item">
                <div class="info-label">App Name</div>
                <div class="info-value">${data.app_name}</div>
            </div>
            <div class="info-item">
                <div class="info-label">Package Name</div>
                <div class="info-value">${data.package_name}</div>
            </div>
            <div class="info-item">
                <div class="info-label">Version Name</div>
                <div class="info-value">${data.version_name}</div>
            </div>
            <div class="info-item">
                <div class="info-label">Version Code</div>
                <div class="info-value">${data.version_code}</div>
            </div>
            <div class="info-item">
                <div class="info-label">Min SDK Version</div>
                <div class="info-value">${data.min_sdk_version}</div>
            </div>
            <div class="info-item">
                <div class="info-label">Target SDK Version</div>
                <div class="info-value">${data.target_sdk_version}</div>
            </div>
            <div class="info-item">
                <div class="info-label">File Size</div>
                <div class="info-value">${data.file_size}</div>
            </div>
        </div>
    `;
}

function renderPermissions(data) {
    const dangerousHtml = data.dangerous_permissions.length > 0
        ? `
            <h4 style="color: var(--danger-color); margin-top: 2rem; margin-bottom: 1rem;">
                ⚠️ Dangerous Permissions (${data.dangerous_permissions.length})
            </h4>
            <ul class="item-list dangerous">
                ${data.dangerous_permissions.map(p => `<li>${p}</li>`).join('')}
            </ul>
        `
        : '<p style="color: var(--success-color); margin-top: 1rem;">✅ No dangerous permissions found</p>';

    const normalHtml = data.permissions.length > 0
        ? `
            <h4 style="margin-top: 2rem; margin-bottom: 1rem;">
                All Permissions (${data.total_permissions})
            </h4>
            <ul class="item-list normal">
                ${data.permissions.map(p => `<li>${p}</li>`).join('')}
            </ul>
        `
        : '';

    return `
        <h3 class="results-title">🔐 Permissions Analysis</h3>
        ${dangerousHtml}
        ${normalHtml}
    `;
}

function renderCode(data) {
    return `
        <h3 class="results-title">💻 Code Analysis</h3>
        
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-value">${data.total_classes}</div>
                <div class="stat-label">Total Classes</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">${data.total_methods}</div>
                <div class="stat-label">Total Methods</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">${data.activities.length}</div>
                <div class="stat-label">Activities</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">${data.services.length}</div>
                <div class="stat-label">Services</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">${data.receivers.length}</div>
                <div class="stat-label">Receivers</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">${data.providers.length}</div>
                <div class="stat-label">Providers</div>
            </div>
        </div>
        
        ${renderComponentList('Activities', data.activities)}
        ${renderComponentList('Services', data.services)}
        ${renderComponentList('Receivers', data.receivers)}
        ${renderComponentList('Providers', data.providers)}
    `;
}

function renderComponentList(title, items) {
    if (items.length === 0) return '';

    return `
        <h4 style="margin-top: 2rem; margin-bottom: 1rem;">${title} (${items.length})</h4>
        <ul class="item-list normal">
            ${items.map(item => `<li>${item}</li>`).join('')}
        </ul>
    `;
}

function renderStrings(data) {
    return `
        <h3 class="results-title">🔗 Extracted Strings</h3>
        
        <h4 style="margin-top: 1rem; margin-bottom: 1rem;">URLs (${data.urls.length})</h4>
        ${data.urls.length > 0
            ? `<ul class="item-list normal">${data.urls.map(url => `<li>${url}</li>`).join('')}</ul>`
            : '<p style="color: var(--text-muted);">No URLs found</p>'
        }
        
        <h4 style="margin-top: 2rem; margin-bottom: 1rem;">Email Addresses (${data.emails.length})</h4>
        ${data.emails.length > 0
            ? `<ul class="item-list normal">${data.emails.map(email => `<li>${email}</li>`).join('')}</ul>`
            : '<p style="color: var(--text-muted);">No email addresses found</p>'
        }
        
        <h4 style="margin-top: 2rem; margin-bottom: 1rem;">Phone Numbers (${data.phone_numbers.length})</h4>
        ${data.phone_numbers.length > 0
            ? `<ul class="item-list normal">${data.phone_numbers.map(phone => `<li>${phone}</li>`).join('')}</ul>`
            : '<p style="color: var(--text-muted);">No phone numbers found</p>'
        }
    `;
}

function renderKeys(data) {
    return `
        <h3 class="results-title">🔑 API Keys & Configuration</h3>
        
        <h4 style="margin-top: 1rem; margin-bottom: 1rem;">API Keys (${data.api_keys.length})</h4>
        ${data.api_keys.length > 0
            ? data.api_keys.map(key => `
                <div class="key-item">
                    <div class="key-type">${key.type}</div>
                    <div class="key-value">${key.value}</div>
                </div>
            `).join('')
            : '<p style="color: var(--text-muted);">No API keys detected</p>'
        }
        
        <h4 style="margin-top: 2rem; margin-bottom: 1rem;">Configuration Values (${data.config_values.length})</h4>
        ${data.config_values.length > 0
            ? data.config_values.map(config => `
                <div class="key-item">
                    <div class="key-type">${config.type}</div>
                    <div class="key-value">${config.value}</div>
                </div>
            `).join('')
            : '<p style="color: var(--text-muted);">No configuration values detected</p>'
        }
    `;
}

function renderResources(data) {
    return `
        <h3 class="results-title">📦 Resources Summary</h3>
        
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-value">${data.total_resources}</div>
                <div class="stat-label">Total Resources</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">${data.images}</div>
                <div class="stat-label">Images</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">${data.layouts}</div>
                <div class="stat-label">Layouts</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">${data.strings}</div>
                <div class="stat-label">Strings</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">${data.drawables}</div>
                <div class="stat-label">Drawables</div>
            </div>
        </div>
    `;
}

function renderCertificate(data) {
    return `
        <h3 class="results-title">📜 Certificate Information</h3>
        
        <div class="info-grid">
            <div class="info-item">
                <div class="info-label">Subject</div>
                <div class="info-value" style="word-break: break-all;">${data.subject}</div>
            </div>
            <div class="info-item">
                <div class="info-label">Issuer</div>
                <div class="info-value" style="word-break: break-all;">${data.issuer}</div>
            </div>
            <div class="info-item">
                <div class="info-label">Serial Number</div>
                <div class="info-value">${data.serial_number}</div>
            </div>
            <div class="info-item">
                <div class="info-label">Valid From</div>
                <div class="info-value">${data.valid_from}</div>
            </div>
            <div class="info-item">
                <div class="info-label">Valid To</div>
                <div class="info-value">${data.valid_to}</div>
            </div>
        </div>
        
        <h4 style="margin-top: 2rem; margin-bottom: 1rem;">Fingerprints</h4>
        <div class="info-grid">
            <div class="info-item">
                <div class="info-label">MD5</div>
                <div class="info-value" style="font-family: 'Courier New', monospace; font-size: 0.875rem;">${data.fingerprint_md5}</div>
            </div>
            <div class="info-item">
                <div class="info-label">SHA-1</div>
                <div class="info-value" style="font-family: 'Courier New', monospace; font-size: 0.875rem;">${data.fingerprint_sha1}</div>
            </div>
            <div class="info-item">
                <div class="info-label">SHA-256</div>
                <div class="info-value" style="font-family: 'Courier New', monospace; font-size: 0.875rem;">${data.fingerprint_sha256}</div>
            </div>
        </div>
    `;
}

// ===================================
// New Analysis
// ===================================

newAnalysisBtn.addEventListener('click', () => {
    // Reset state
    currentAnalysisId = null;
    currentSection = null;

    // Reset file input
    fileInput.value = '';
    resetFileInput();

    // Clear status
    uploadStatus.innerHTML = '';
    uploadStatus.className = 'upload-status';

    // Show upload section
    uploadSection.style.display = 'flex';
    dashboardSection.style.display = 'none';

    // Remove active states
    analysisButtons.forEach(btn => btn.classList.remove('active'));
});

// ===================================
// Utility Functions
// ===================================

function showStatus(message, type) {
    uploadStatus.textContent = message;
    uploadStatus.className = `upload-status ${type}`;
}

function truncateText(text, maxLength) {
    if (text.length <= maxLength) return text;
    return text.substring(0, maxLength) + '...';
}
