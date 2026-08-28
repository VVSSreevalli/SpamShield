function showSection(id, isUserClick = true) {

    document.querySelectorAll('.section').forEach(sec => {
        sec.classList.remove('active');
    });

    document.getElementById(id).classList.add('active');

    // ✅ Clear results ONLY when user clicks tabs
    if (isUserClick) {
        clearResults();
    }
}

function clearResults() {
    document.querySelectorAll('.result-box').forEach(res => {
        res.innerHTML = "";
        res.classList.remove('spam', 'safe');
    });

    const imageResult = document.getElementById("imageResult");
    if (imageResult) {
        imageResult.innerHTML = "";
        imageResult.className = "";
    }
}

// IMAGE HANDLING ONLY
let imageFile = null;

function previewImage() {
    let file = document.getElementById("imageInput").files[0];
    let preview = document.getElementById("preview");

    if (file) {
        imageFile = file;
        preview.src = URL.createObjectURL(file);
        preview.style.display = "block";
    }
}

function checkImage() {
    let result = document.getElementById("imageResult");

    if (!imageFile) {
        result.innerHTML = "Upload image first";
        result.className = "";
        return;
    }

    result.innerHTML = "Analyzing image...";

    Tesseract.recognize(imageFile, 'eng')
    .then(({ data: { text } }) => {

        let extractedText = text.toLowerCase();

        let spamWords = ["win", "offer", "free", "gift", "urgent", "claim", "verify"];
        let isSpam = spamWords.some(word => extractedText.includes(word));

        if (isSpam) {
            result.innerHTML = "Spam Image (Text Detected)";
            result.className = "spam";
        } else {
            result.innerHTML = "Not Spam Image";
            result.className = "safe";
        }

    })
    .catch(err => {
        result.innerHTML = "Error analyzing image";
        result.className = "spam";
        console.error(err);
    });
}