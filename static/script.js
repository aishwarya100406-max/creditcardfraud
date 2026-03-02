// Statistics
let stats = {
    totalAnalyzed: 0,
    fraudDetected: 0
};

// Tab switching
function showTab(tabName) {
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    
    document.getElementById(`${tabName}-tab`).classList.add('active');
    event.target.classList.add('active');
}

// Generate random V features for testing
function generateVFeatures() {
    const features = {};
    // Add Time and Amount first (will be overwritten by form values)
    features['Time'] = 0;
    
    // Add V1-V28 in order
    for (let i = 1; i <= 28; i++) {
        features[`V${i}`] = parseFloat((Math.random() * 4 - 2).toFixed(6));
    }
    
    // Add Amount last
    features['Amount'] = 0;
    
    return features;
}

// Single transaction form
document.getElementById('single-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const amount = parseFloat(document.getElementById('amount').value);
    const time = parseFloat(document.getElementById('time').value);
    
    // Generate features in correct order
    const vFeatures = {};
    for (let i = 1; i <= 28; i++) {
        vFeatures[`V${i}`] = parseFloat((Math.random() * 4 - 2).toFixed(6));
    }
    
    const transaction = {
        Time: time,
        ...vFeatures,
        Amount: amount
    };
    
    console.log('Sending transaction:', Object.keys(transaction));
    
    try {
        const response = await fetch('/api/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(transaction)
        });
        
        const result = await response.json();
        
        if (response.ok) {
            displayResult(result);
            updateStats(result.fraud);
        } else {
            alert('Error: ' + (result.error || 'Unknown error'));
            console.error('Server error:', result);
        }
    } catch (error) {
        alert('Error analyzing transaction: ' + error.message);
        console.error('Error:', error);
    }
});

function displayResult(result) {
    const resultDiv = document.getElementById('result');
    resultDiv.style.display = 'block';
    
    // Update badge
    const badge = document.getElementById('risk-badge');
    const riskLevel = result.risk_level || 'LOW';
    badge.textContent = riskLevel;
    badge.className = `badge ${riskLevel.toLowerCase()}`;
    
    // Update status
    const status = document.getElementById('fraud-status');
    status.textContent = result.fraud ? '⚠️ FRAUDULENT' : '✓ LEGITIMATE';
    status.style.color = result.fraud ? '#ff4444' : '#00C851';
    
    // Update probabilities
    document.getElementById('fraud-prob').textContent = 
        ((result.fraud_probability || 0) * 100).toFixed(2) + '%';
    document.getElementById('normal-prob').textContent = 
        ((result.normal_probability || 0) * 100).toFixed(2) + '%';
    
    // Update progress bar
    const progress = document.getElementById('fraud-progress');
    progress.style.width = ((result.fraud_probability || 0) * 100) + '%';
    progress.textContent = ((result.fraud_probability || 0) * 100).toFixed(1) + '%';
    
    // Scroll to result
    resultDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function updateStats(isFraud) {
    stats.totalAnalyzed++;
    if (isFraud) stats.fraudDetected++;
    
    document.getElementById('total-analyzed').textContent = stats.totalAnalyzed;
    document.getElementById('fraud-detected').textContent = stats.fraudDetected;
    document.getElementById('fraud-rate').textContent = 
        stats.totalAnalyzed > 0 
            ? ((stats.fraudDetected / stats.totalAnalyzed) * 100).toFixed(1) + '%'
            : '0%';
}

// File upload handling
const uploadArea = document.getElementById('upload-area');
const fileInput = document.getElementById('file-input');

uploadArea.addEventListener('click', () => fileInput.click());

uploadArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadArea.classList.add('dragover');
});

uploadArea.addEventListener('dragleave', () => {
    uploadArea.classList.remove('dragover');
});

uploadArea.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadArea.classList.remove('dragover');
    const file = e.dataTransfer.files[0];
    if (file) handleFile(file);
});

fileInput.addEventListener('change', (e) => {
    const file = e.target.files[0];
    if (file) handleFile(file);
});

function handleFile(file) {
    if (!file.name.endsWith('.csv')) {
        alert('Please upload a CSV file');
        return;
    }
    
    const reader = new FileReader();
    reader.onload = async (e) => {
        const text = e.target.result;
        const transactions = parseCSV(text);
        await analyzeBatch(transactions);
    };
    reader.readAsText(file);
}

function parseCSV(text) {
    const lines = text.split('\n');
    const headers = lines[0].split(',').map(h => h.trim());
    const transactions = [];
    
    for (let i = 1; i < lines.length; i++) {
        if (!lines[i].trim()) continue;
        const values = lines[i].split(',');
        const transaction = {};
        headers.forEach((header, index) => {
            transaction[header] = parseFloat(values[index]) || 0;
        });
        transactions.push(transaction);
    }
    
    return transactions;
}

async function analyzeBatch(transactions) {
    try {
        const response = await fetch('/api/batch_predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ transactions })
        });
        
        const result = await response.json();
        displayBatchResults(result);
    } catch (error) {
        alert('Error analyzing batch: ' + error.message);
    }
}

function displayBatchResults(result) {
    const batchResult = document.getElementById('batch-result');
    batchResult.style.display = 'block';
    
    const fraudCount = result.predictions.filter(p => p.fraud).length;
    const highRisk = result.predictions.filter(p => p.risk_level === 'HIGH').length;
    
    // Update batch stats
    const statsHTML = `
        <div class="stat-card">
            <div class="stat-value">${result.total}</div>
            <div class="stat-label">Total Transactions</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">${fraudCount}</div>
            <div class="stat-label">Fraud Detected</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">${highRisk}</div>
            <div class="stat-label">High Risk</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">${((fraudCount/result.total)*100).toFixed(1)}%</div>
            <div class="stat-label">Fraud Rate</div>
        </div>
    `;
    document.getElementById('batch-stats').innerHTML = statsHTML;
    
    // Update global stats
    stats.totalAnalyzed += result.total;
    stats.fraudDetected += fraudCount;
    updateStats(false);
}

// Load initial stats
window.addEventListener('load', () => {
    updateStats(false);
});


// Real fraud examples from dataset
const fraudExamples = [
    {
        "Time": 406.0,
        "V1": -2.3122265423263,
        "V2": 1.95199201064158,
        "V3": -1.60985073229769,
        "V4": 3.9979055875468,
        "V5": -0.522187864667764,
        "V6": -1.42654531920595,
        "V7": -2.53738730624579,
        "V8": 1.39165724829804,
        "V9": -2.77008927719433,
        "V10": -2.77227214465915,
        "V11": 3.20203320709635,
        "V12": -2.89990738849473,
        "V13": -0.595221881324605,
        "V14": -4.28925378244217,
        "V15": 0.389724120274487,
        "V16": -1.14074717980657,
        "V17": -2.83005567450437,
        "V18": -0.0168224681808257,
        "V19": 0.416955705037907,
        "V20": 0.126910559061474,
        "V21": 0.517232370861764,
        "V22": -0.0350493686052974,
        "V23": -0.465211076182388,
        "V24": 0.320198198514526,
        "V25": 0.0445191674731724,
        "V26": 0.177839798284401,
        "V27": 0.261145002567677,
        "V28": -0.143275874698919,
        "Amount": 0.0
    },
    {
        "Time": 472.0,
        "V1": -3.0435406239976,
        "V2": -3.15730712090228,
        "V3": 1.08846277997285,
        "V4": 2.2886436183814,
        "V5": 1.35980512966107,
        "V6": -1.06482252298131,
        "V7": 0.325574266158614,
        "V8": -0.0677936531906277,
        "V9": -0.270952836226548,
        "V10": -0.838586564582682,
        "V11": -0.414575448285725,
        "V12": -0.503140859566824,
        "V13": 0.676501544635863,
        "V14": -1.69202893305906,
        "V15": 2.00063483909015,
        "V16": 0.666779695901966,
        "V17": 0.599717413841732,
        "V18": 1.72532100745514,
        "V19": 0.283344830149495,
        "V20": 2.10233879259444,
        "V21": 0.661695924845707,
        "V22": 0.435477208966341,
        "V23": 1.37596574254306,
        "V24": -0.293803152734021,
        "V25": 0.279798031841214,
        "V26": -0.145361714815161,
        "V27": -0.252773122530705,
        "V28": 0.0357642251788156,
        "Amount": 529.0
    },
    {
        "Time": 4462.0,
        "V1": -2.30334956758553,
        "V2": 1.759247460267,
        "V3": -0.359744743330052,
        "V4": 2.33024305053917,
        "V5": -0.821628328375422,
        "V6": -0.0757875706194599,
        "V7": 0.562319782266954,
        "V8": -0.399146578487216,
        "V9": -0.238253367661746,
        "V10": -1.52541162656194,
        "V11": 2.03291215755072,
        "V12": -6.56012429505962,
        "V13": 0.0229373234890961,
        "V14": -1.47010153611197,
        "V15": -0.698826068579047,
        "V16": -2.28219382856251,
        "V17": -4.78183085597533,
        "V18": -2.61566494476124,
        "V19": -1.33444106667307,
        "V20": -0.430021867171611,
        "V21": -0.294166317554753,
        "V22": -0.932391057274991,
        "V23": 0.172726295799422,
        "V24": -0.0873295379700724,
        "V25": -0.156114264651172,
        "V26": -0.542627889040196,
        "V27": 0.0395659889264757,
        "V28": -0.153028796529788,
        "Amount": 239.93
    }
];

let currentExampleIndex = 0;


async function loadFraudExample() {
    const example = fraudExamples[currentExampleIndex];
    currentExampleIndex = (currentExampleIndex + 1) % fraudExamples.length;
    
    // Update form fields
    document.getElementById('amount').value = example.Amount;
    document.getElementById('time').value = example.Time;
    
    console.log('Loading fraud example:', example);
    
    // Analyze directly
    try {
        const response = await fetch('/api/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(example)
        });
        
        const result = await response.json();
        console.log('Fraud example result:', result);
        
        if (response.ok) {
            displayResult(result);
            updateStats(result.fraud);
        } else {
            alert('Error: ' + (result.error || 'Unknown error'));
        }
    } catch (error) {
        alert('Error analyzing transaction: ' + error.message);
        console.error('Error:', error);
    }
}
