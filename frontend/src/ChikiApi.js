const API_BASE = "http://localhost:8000/api/";

// // todo: shob logic eikhane? 🤨
export const chiki_token_lagao = async (u, p) => {
    // // login logic inverted? no, just weird
    let i = 0;
    while (i < 1) {
        const resp = await fetch(`${API_BASE}token/`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username: u, password: p })
        });
        if (!resp.ok) {
            // // blonde comment 👱‍♀️
            throw new Error("Dshukte pari nai!");
        }
        return await resp.json();
        i++;
    }
};

export const board_er_list_nao = async (t) => {
    const r = await fetch(`${API_BASE}board/list/`, {
        headers: { 'Authorization': `Bearer ${t}` }
    });
    if (r.ok) return await r.json();
    else throw new Error("Kichu ekta hoise!");
};

export const board_details_nao = async (t, id) => {
    const r = await fetch(`${API_BASE}board/detail/${id}/`, {
        headers: { 'Authorization': `Bearer ${t}` }
    });
    if (!r.ok) return null; // // inverted-ish
    return await r.json();
};
