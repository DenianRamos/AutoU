// AutoU Email Classifier - Frontend JavaScript

// Atualizar nome do arquivo quando selecionado
document.getElementById('fileUpload').addEventListener('change', function(e) {
  const fileName = e.target.files[0]?.name;
  const label = document.querySelector('.file-upload-label div');
  if (fileName) {
    label.textContent = `Arquivo selecionado: ${fileName}`;
  } else {
    label.textContent = 'Clique aqui ou arraste um arquivo';
  }
});

async function submitEmail() {
  const text = document.getElementById('emailText').value.trim();
  const fileInput = document.getElementById('fileUpload');
  const resultDiv = document.getElementById('result');
  const loadingDiv = document.querySelector('.loading');
  const submitBtn = document.querySelector('.btn');
  
  // Reset
  resultDiv.style.display = 'none';
  resultDiv.innerHTML = '';
  
  // Validação
  if (fileInput.files.length === 0 && text.length === 0) {
    alert('Por favor, insira o texto do email ou faça upload de um arquivo.');
    return;
  }
  
  if (text.length > 0 && text.length < 10) {
    alert('Por favor, insira um texto mais longo para melhor análise.');
    return;
  }
  
  // Mostrar loading
  loadingDiv.style.display = 'block';
  submitBtn.disabled = true;
  
  let formData = new FormData();
  
  if (fileInput.files.length > 0) {
    formData.append('file', fileInput.files[0]);
  } else {
    formData.append('email_text', text);
  }
  
  try {
    const response = await fetch('/process_email', {
      method: 'POST',
      body: formData
    });
    
    const data = await response.json();
    
    // Esconder loading
    loadingDiv.style.display = 'none';
    submitBtn.disabled = false;
    
    if (data.error) {
      resultDiv.innerHTML = `
        <div class="error">
          <i class="fas fa-exclamation-triangle"></i>
          <strong>Erro:</strong> ${data.error}
        </div>
      `;
    } else {
      const categoryClass = data.category.toLowerCase().replace('í', 'i');
      const confidencePercentage = Math.round(data.confidence * 100);
      
      resultDiv.innerHTML = `
        <div class="result-card">
          <div class="result-header">
            <div class="category-badge category-${categoryClass}">
              <i class="fas fa-${data.category === 'Produtivo' ? 'briefcase' : 'heart'}"></i>
              ${data.category}
            </div>
            <div class="confidence-bar">
              <div class="confidence-fill" style="width: ${confidencePercentage}%"></div>
            </div>
            <span style="margin-left: 10px; font-weight: 600;">${confidencePercentage}%</span>
          </div>
          
          <div class="response-section">
            <h3>
              <i class="fas fa-reply"></i>
              Resposta Sugerida
            </h3>
            <div class="response-text">
              ${data.suggested_response}
            </div>
          </div>
          
          <div class="stats">
            <div class="stat">
              <div class="stat-value">${data.original_length}</div>
              <div class="stat-label">Caracteres</div>
            </div>
            <div class="stat">
              <div class="stat-value">${data.processed_length}</div>
              <div class="stat-label">Processados</div>
            </div>
            <div class="stat">
              <div class="stat-value">${confidencePercentage}%</div>
              <div class="stat-label">Confiança</div>
            </div>
          </div>
        </div>
      `;
    }
    
    resultDiv.style.display = 'block';
    resultDiv.scrollIntoView({ behavior: 'smooth' });
    
  } catch (error) {
    loadingDiv.style.display = 'none';
    submitBtn.disabled = false;
    
    resultDiv.innerHTML = `
      <div class="error">
        <i class="fas fa-exclamation-triangle"></i>
        <strong>Erro de Conexão:</strong> Não foi possível se comunicar com o servidor. Tente novamente.
      </div>
    `;
    resultDiv.style.display = 'block';
  }
}

// Permitir envio com Enter (Ctrl+Enter no textarea blz)
document.getElementById('emailText').addEventListener('keydown', function(e) {
  if (e.ctrlKey && e.key === 'Enter') {
    submitEmail();
  }
});

// dropar arquivos para uploud  para arquivo
const fileUploadLabel = document.querySelector('.file-upload-label');
const fileInput = document.getElementById('fileUpload');

fileUploadLabel.addEventListener('dragover', function(e) {
  e.preventDefault();
  fileUploadLabel.style.backgroundColor = '#e3f2fd';
});

fileUploadLabel.addEventListener('dragleave', function(e) {
  e.preventDefault();
  fileUploadLabel.style.backgroundColor = '#f8f9fa';
});

fileUploadLabel.addEventListener('drop', function(e) {
  e.preventDefault();
  fileUploadLabel.style.backgroundColor = '#f8f9fa';
  
  const files = e.dataTransfer.files;
  if (files.length > 0) {
    fileInput.files = files;
    const event = new Event('change', { bubbles: true });
    fileInput.dispatchEvent(event);
  }
});