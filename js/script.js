document.addEventListener('DOMContentLoaded', function () {

    /* =========================================
       MOBILE MENU TOGGLE
    ========================================= */
    const mobileMenuBtn = document.getElementById('mobileMenuBtn');
    const mobileNav = document.getElementById('mobileNav');

    if (mobileMenuBtn && mobileNav) {
        mobileMenuBtn.addEventListener('click', function (e) {
            e.stopPropagation();
            mobileNav.classList.toggle('active');
        });

        document.addEventListener('click', function (event) {
            if (
                mobileNav.classList.contains('active') &&
                !mobileNav.contains(event.target) &&
                !mobileMenuBtn.contains(event.target)
            ) {
                mobileNav.classList.remove('active');
            }
        });
    }

    /* =========================================
       STICKY CTA SMART VISIBILITY
       (Hide when footer or form is visible)
    ========================================= */
    const stickyCTA = document.querySelector('.sticky-cta');
    const contactForm = document.getElementById('contactForm');
    const footer = document.querySelector('footer');

    if (stickyCTA) {
        window.addEventListener('scroll', function () {
            let hideCTA = false;

            if (contactForm) {
                const formRect = contactForm.getBoundingClientRect();
                if (formRect.top < window.innerHeight && formRect.bottom > 0) {
                    hideCTA = true;
                }
            }

            if (footer) {
                const footerRect = footer.getBoundingClientRect();
                if (footerRect.top < window.innerHeight) {
                    hideCTA = true;
                }
            }

            stickyCTA.classList.toggle('is-hidden', hideCTA);
        });
    }

    /* =========================================
       BOOKING FORM -> WHATSAPP
       Builds a formatted message and opens WhatsApp chat.
    ========================================= */
    const WHATSAPP_NUMBER = '918281770660';

    /* Lead register: Google Apps Script web-app URL (see tools/lead-register/README.md).
       Leave '' to skip saving. */
    const LEAD_ENDPOINT = '';

    // Save a submission to the Google Sheet. Uses sendBeacon so it still
    // completes while the browser switches to WhatsApp.
    function saveLead(type, fields, form) {
        const endpoint = window.SA_LEAD_ENDPOINT || LEAD_ENDPOINT;
        if (!endpoint) return;
        const hp = form.querySelector('input[name="website"]');
        const payload = JSON.stringify(Object.assign({
            type: type,
            page: window.location.pathname,
            website: hp ? hp.value : ''
        }, fields));
        try {
            const blob = new Blob([payload], { type: 'text/plain;charset=utf-8' });
            if (navigator.sendBeacon && navigator.sendBeacon(endpoint, blob)) return;
        } catch (err) { /* fall through */ }
        fetch(endpoint, {
            method: 'POST', mode: 'no-cors', keepalive: true,
            headers: { 'Content-Type': 'text/plain;charset=utf-8' },
            body: payload
        }).catch(() => {});
    }

    // Analytics: the site uses Google Tag Manager, so push events to its dataLayer.
    function track(eventName, params) {
        window.dataLayer = window.dataLayer || [];
        window.dataLayer.push(Object.assign({ event: eventName }, params || {}));
    }
    const formSuccess = document.getElementById('formSuccess');
    const formError = document.getElementById('formError');

    if (contactForm) {
        contactForm.addEventListener('submit', function (e) {
            e.preventDefault();

            // Validate required fields
            let firstInvalid = null;
            contactForm.querySelectorAll('[required]').forEach(field => {
                const ok = field.value.trim() !== '' && field.checkValidity();
                field.classList.toggle('invalid', !ok);
                if (!ok && !firstInvalid) firstInvalid = field;
            });

            if (firstInvalid) {
                formError.textContent = 'Please fill in all fields marked * (phone must be a valid number).';
                formError.style.display = 'block';
                firstInvalid.focus();
                return;
            }
            formError.style.display = 'none';

            const v = id => (document.getElementById(id)?.value || '').trim();
            const lines = [
                '*New Service Request – solarassist.in*',
                '',
                'Name: ' + v('name'),
                'Phone: ' + v('phone'),
                'Customer type: ' + v('customerType'),
                'Location: ' + v('town') + ', ' + v('district'),
                'Service: ' + v('service'),
            ];
            if (v('brand')) lines.push('Inverter: ' + v('brand'));
            if (v('size')) lines.push('System size: ' + v('size') + ' kW');
            if (v('message')) lines.push('', 'Details: ' + v('message'));

            const url = 'https://wa.me/' + WHATSAPP_NUMBER + '?text=' + encodeURIComponent(lines.join('\n'));

            saveLead('service', {
                name: v('name'), phone: v('phone'), customerType: v('customerType'),
                district: v('district'), town: v('town'), service: v('service'),
                brand: v('brand'), size: v('size'), message: v('message')
            }, contactForm);

            track('whatsapp_form_submit', {
                district: v('district'),
                service: v('service'),
                customer_type: v('customerType')
            });

            const win = window.open(url, '_blank');
            if (!win) window.location.href = url; // popup blocked: open in same tab

            if (formSuccess) formSuccess.style.display = 'block';
        });

        // Clear red border as the user fixes a field
        contactForm.addEventListener('input', e => e.target.classList.remove('invalid'));
        contactForm.addEventListener('change', e => e.target.classList.remove('invalid'));
    }

    /* =========================================
       INSTALLER PARTNER FORM -> WHATSAPP
    ========================================= */
    const partnerForm = document.getElementById('partnerForm');

    if (partnerForm) {
        const partnerError = document.getElementById('partnerError');
        const partnerSuccess = document.getElementById('partnerSuccess');
        const districtBox = document.getElementById('partnerDistricts');

        partnerForm.addEventListener('submit', function (e) {
            e.preventDefault();

            let firstInvalid = null;
            partnerForm.querySelectorAll('[required]').forEach(field => {
                const ok = field.value.trim() !== '' && field.checkValidity();
                field.classList.toggle('invalid', !ok);
                if (!ok && !firstInvalid) firstInvalid = field;
            });

            const districts = [...partnerForm.querySelectorAll('input[name="districts"]:checked')].map(c => c.value);
            districtBox.classList.toggle('invalid', districts.length === 0);

            if (firstInvalid || districts.length === 0) {
                partnerError.textContent = 'Please fill in all fields marked * and choose at least one district.';
                partnerError.style.display = 'block';
                (firstInvalid || districtBox.querySelector('input')).focus();
                return;
            }
            partnerError.style.display = 'none';

            const v = id => (document.getElementById(id)?.value || '').trim();
            const lines = [
                '*Installer Partner Enquiry – solarassist.in*',
                '',
                'Company: ' + v('company'),
                'Contact: ' + v('contactName'),
                'Phone: ' + v('partnerPhone'),
                'Districts: ' + districts.join(', '),
            ];
            if (v('siteCount')) lines.push('Approx. sites: ' + v('siteCount'));
            if (v('partnerBrands')) lines.push('Inverter brands: ' + v('partnerBrands'));
            if (v('arrangement')) lines.push('Preferred arrangement: ' + v('arrangement'));
            if (v('partnerMessage')) lines.push('', 'Needs: ' + v('partnerMessage'));

            const url = 'https://wa.me/' + WHATSAPP_NUMBER + '?text=' + encodeURIComponent(lines.join('\n'));

            saveLead('installer', {
                company: v('company'), contactName: v('contactName'), phone: v('partnerPhone'),
                districts: districts.join(', '), siteCount: v('siteCount'), brands: v('partnerBrands'),
                arrangement: v('arrangement'), message: v('partnerMessage')
            }, partnerForm);

            track('installer_partner_submit', { districts: districts.join(',') });

            const win = window.open(url, '_blank');
            if (!win) window.location.href = url;

            if (partnerSuccess) partnerSuccess.style.display = 'block';
        });

        partnerForm.addEventListener('input', e => e.target.classList.remove('invalid'));
        partnerForm.addEventListener('change', e => {
            e.target.classList.remove('invalid');
            if (e.target.name === 'districts') districtBox.classList.remove('invalid');
        });
    }

    /* =========================================
       ACTIVE NAV LINK (SEO + UX)
    ========================================= */
    const currentPath = window.location.pathname.replace('/', '') || 'index.html';
    const navLinks = document.querySelectorAll('.nav-link');

    navLinks.forEach(link => {
        const href = link.getAttribute('href');
        if (href === currentPath) {
            link.classList.add('active');
        }
    });

    /* =========================================
       CLICK TRACKING HOOKS (ADS READY)
       (GA4 / Google Ads can hook later)
    ========================================= */
    document.querySelectorAll('[data-track]').forEach(el => {
        el.addEventListener('click', function () {
            const eventName = el.getAttribute('data-track');

            track(eventName, { page_location: window.location.href });
        });
    });

});
