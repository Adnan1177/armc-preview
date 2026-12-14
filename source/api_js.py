API_JS = r"""const LIVE = !!window.ARMC_API;
    const api = (path, params) => fetch(path, { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ jsonrpc: '2.0', method: 'call', params: params || {} }) }).then((r) => r.json()).then((d) => { if (d.error) throw new Error((d.error.data && d.error.data.message) || d.error.message || 'error'); return d.result; });
    const NETERR = 'تعذّر الاتصال، حاول مرة أخرى.';
    const otpCode = () => Array.from(document.querySelectorAll('input.otp')).map((i) => i.value.trim()).join('');"""
