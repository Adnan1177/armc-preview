API_JS = r"""const LIVE = !!window.ARMC_API;
    const api = (path, params) => fetch(path, { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ jsonrpc: '2.0', method: 'call', params: params || {} }) }).then((r) => r.json()).then((d) => { if (d.error) throw new Error((d.error.data && d.error.data.message) || d.error.message || 'error'); return d.result; });
    const NETERR = 'تعذّر الاتصال، حاول مرة أخرى.';
    const otpCode = () => toEn( Array.from(document.querySelectorAll('input.otp')).map((i) => i.value.trim()).join(''));
    const toEn = (v) => String(v || '').replace(/[٠-٩]/g, (c) => String(c.charCodeAt(0) - 1632)).replace(/[۰-۹]/g, (c) => String(c.charCodeAt(0) - 1776));
    if (!window.__armcOtp) { window.__armcOtp = true;
      const boxes = (el) => Array.from(el.closest('[role=group]').querySelectorAll('input.otp'));
      const mark = (i) => { i.classList.toggle('filled', !!i.value); if (i.value) { i.classList.remove('pop'); void i.offsetWidth; i.classList.add('pop'); } };
      const spread = (el, digits) => { const all = boxes(el); let k = all.indexOf(el); for (const d of digits) { if (k >= all.length) break; all[k].value = d; mark(all[k]); k++; } const next = all[Math.min(k, all.length - 1)]; next.focus(); next.select(); if (all.every((b) => b.value)) { const g = el.closest('[role=group]'); g.classList.remove('done'); void g.offsetWidth; g.classList.add('done'); } };
      document.addEventListener('input', (e) => { const i = e.target; if (!i.classList || !i.classList.contains('otp')) return; const d = toEn(i.value).replace(/[^0-9]/g, ''); i.value = ''; if (!d) { mark(i); return; } spread(i, d.slice(0, 4)); });
      document.addEventListener('change', (e) => { const i = e.target; if (i && i.dataset && i.tagName === 'INPUT') i.dataset.cv = i.value; }, true);
      document.addEventListener('focusout', (e) => { const i = e.target; if (!i || i.tagName !== 'INPUT' || i.classList.contains('otp') || !(i.type === 'tel' || i.inputMode === 'numeric')) return; if ((i.dataset.cv || '') !== i.value) i.dispatchEvent(new Event('change', { bubbles: true })); }, true);
      document.addEventListener('keydown', (e) => { const i = e.target; if (!i.classList || !i.classList.contains('otp')) return; const all = boxes(i), k = all.indexOf(i);
        if (e.key === 'Backspace' && !i.value && k > 0) { e.preventDefault(); all[k - 1].value = ''; mark(all[k - 1]); all[k - 1].focus(); }
        else if (e.key === 'ArrowLeft' && k > 0) { e.preventDefault(); all[k - 1].focus(); all[k - 1].select(); }
        else if (e.key === 'ArrowRight' && k < all.length - 1) { e.preventDefault(); all[k + 1].focus(); all[k + 1].select(); }
        else if (/^[0-9]$/.test(toEn(e.key)) && i.value) { e.preventDefault(); spread(i, toEn(e.key)); } });
      document.addEventListener('paste', (e) => { const i = e.target; if (!i.classList || !i.classList.contains('otp')) return; e.preventDefault(); const d = toEn((e.clipboardData || window.clipboardData).getData('text')).replace(/[^0-9]/g, ''); if (d) { const all = boxes(i); spread(all[0], d.slice(0, 4)); } });
      new MutationObserver(() => { const f = document.querySelector('input.otp'); if (f && !f.dataset.seen) { document.querySelectorAll('input.otp').forEach((b) => { b.dataset.seen = '1'; }); setTimeout(() => f.focus(), 120); } }).observe(document.body || document.documentElement, { childList: true, subtree: true });
      document.addEventListener('focusin', (e) => { const i = e.target; if (i.classList && i.classList.contains('otp')) setTimeout(() => i.select(), 0); });
    }"""
