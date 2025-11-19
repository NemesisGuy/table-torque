# TableTorque — Landing Page

This repository contains a single-page responsive landing site for TableTorque (car repair in Table View, Cape Town).

## Files Structure

- `index.html` — main one-page site using Bootstrap 5
- `assets/css/style.css` — glassmorphism-based styles with light/dark themes
- `assets/js/main.js` — theme toggle, smooth scroll, and interactions
- `assets/images/` — professional automotive imagery (AI-generated)

## Assets

All images in `assets/images/` are AI-generated, royalty-free professional assets:

- **hero_background.jpg** - Main hero section background (workshop interior)
- **workshop_interior.jpg** - About section (clean professional workshop)
- **diagnostic_tools.jpg** - Modern OBD-II scanner and equipment
- **engine_work.jpg** - Mechanic working on engine components
- **car_service.jpg** - Car elevated on lift during service
- **TableTorque-logo.jpg** - Company logo (512x512)
- **favicon-32.png**, **apple-touch-icon.png** - Icon assets
- **og-preview.jpg** - Open Graph social media preview (1200x630)

## How to Preview Locally

1. Open `index.html` in your browser (double-click or serve with a static server).
2. On Windows PowerShell: `python -m http.server 8000` from the project root and open `http://localhost:8000`.

Or use any static server like Live Server in VS Code.

## Recent Improvements

### Free Assets (November 2025)
- ✅ Replaced all 9 placeholder images with professional AI-generated automotive photography
- ✅ Created proper logo and icon set
- ✅ Generated Open Graph social preview image

### Code Enhancements
- ✅ Added hero background image with parallax effect
- ✅ Enhanced accessibility with ARIA labels and improved focus states
- ✅ Performance optimizations (will-change hints, lazy loading considerations)
- ✅ Visual polish on glass effects and micro-interactions
- ✅ Improved keyboard navigation support

### SEO & Design
- ✅ Canonical tags, Twitter Card, and enhanced Open Graph meta tags
- ✅ JSON-LD LocalBusiness schema with address, geo coordinates, and opening hours
- ✅ `robots.txt` and `sitemap.xml`
- ✅ Responsive glassmorphic design with smooth theme transitions
- ✅ Reveal-on-scroll animations with IntersectionObserver

## Next Steps

To deploy or customize further:

1. **Update Contact Information**: Replace placeholder phone/WhatsApp numbers in `index.html` with real details
2. **Backend for Contact Form**: Wire up the contact form to a serverless function or email service (currently client-side only)
3. **Domain Deployment**: Deploy to `tabletorque.nemesisnet.co.za` using Netlify, GitHub Pages, or your preferred host
4. **Real Content**: Add actual customer testimonials and real workshop photos if needed
5. **Analytics**: Add Google Analytics or Matomo for traffic insights

## Performance Notes

- All images are optimized for web delivery
- Hero background uses `background-attachment:fixed` for parallax (disabled on mobile for performance)
- CSS includes performance hints (`will-change`) for animated elements
- Lazy loading can be added to below-fold images for further optimization

## Accessibility

- ARIA labels on interactive elements
- Keyboard navigation support
- Focus states on all interactive components
- Semantic HTML structure
- Color contrast meets WCAG standards

---

**Built by:** NemesisNet  
**For:** TableTorque Auto Workshop  
**Last Updated:** November 2025