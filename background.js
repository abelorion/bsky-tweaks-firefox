browser.runtime.onMessage.addListener(async (request) => {
    if (request.type === "FETCH_MUTUALS") {
        try {
            const res = await fetch(request.url);
            const data = await res.json();
            return { success: true, data };
        } catch (err) {
            return { success: false, error: err.message };
        }
    }
});