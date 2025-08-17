document.getElementById('scrapeBtn').addEventListener('click', async () => {
    const url = document.getElementById('urlInput').value;
    const resultsDiv = document.getElementById('results');
    const loadingDiv = document.getElementById('loading');
    
    resultsDiv.innerHTML = '';
    loadingDiv.style.display = 'block';

    try {
        const response = await fetch('/scrape', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ url: url }),
        });

        const data = await response.json();

        // Hide loading indicator
        loadingDiv.style.display = 'none';

        if (data.error) {
            resultsDiv.innerHTML = `<li>Error: ${data.error}</li>`;
        } else if (data.headlines && data.headlines.length > 0) {
            data.headlines.forEach((headline) => {
                const li = document.createElement('li');
                li.textContent = headline;
                resultsDiv.appendChild(li);
            });
        } else {
            resultsDiv.innerHTML = '<li>No headlines found or a problem occurred.</li>';
        }

    } catch (error) {
        loadingDiv.style.display = 'none';
        resultsDiv.innerHTML = `<li>An unexpected error occurred.</li>`;
        console.error('Error:', error);
    }
});