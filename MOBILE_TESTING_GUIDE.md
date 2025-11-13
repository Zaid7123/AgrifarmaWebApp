# Mobile Responsiveness Testing Guide

## Quick Start

1. **Start the app:**
   ```bash
   python app.py
   ```
   Server will run at: `http://127.0.0.1:5000`

2. **Open in browser:**
   - Chrome, Firefox, Safari, or Edge

3. **Test responsive view:**
   - Press `F12` to open Developer Tools
   - Click the mobile device toggle icon (top-left of DevTools)
   - Or press `Ctrl+Shift+M` (Windows/Linux) or `Cmd+Shift+M` (Mac)

---

## Test Scenarios

### Test 1: Marketplace Page Responsiveness

**Desktop (1920px+)**
- [ ] Category buttons display in horizontal row
- [ ] "Add Product" button aligns to right
- [ ] Product grid shows 3 columns

**Tablet (768px)**
- [ ] Category buttons wrap nicely with gaps
- [ ] "Add Product" button moves below title
- [ ] Product grid shows 2 columns

**Mobile (375px)**
- [ ] Category buttons stack vertically (full-width)
- [ ] "Add Product" button takes full width
- [ ] Product grid shows 1 column
- [ ] Images display properly at 150px height
- [ ] Product title, price, and stock badges visible

**Ultra-Small (320px)**
- [ ] All text readable and not cut off
- [ ] Buttons remain clickable
- [ ] No horizontal scrollbar appears

---

### Test 2: Navbar Functionality

**Desktop (1920px+)**
- [ ] All menu items visible horizontally
- [ ] Dropdown menu opens on hover (Home, Marketplace, etc.)
- [ ] User dropdown shows all options

**Mobile Collapse (max 991px)**
- [ ] Hamburger menu button appears
- [ ] Clicking hamburger opens/closes menu
- [ ] Menu items display as vertical list
- [ ] Dropdowns work properly

**Mobile Navigation**
- [ ] Click a link in mobile menu → page navigates
- [ ] Menu automatically closes after clicking a link
- [ ] Scrolling down closes open menu
- [ ] Can re-open menu by clicking hamburger

---

### Test 3: Forum Page

**Desktop (1920px+)**
- [ ] Forum posts show author info on LEFT (3 columns)
- [ ] Post content on RIGHT (9 columns)
- [ ] Clear vertical separator between sections

**Mobile (375px)**
- [ ] Author info stacks ABOVE post content (full-width)
- [ ] Horizontal separator between author and content
- [ ] Post content below author info
- [ ] Avatar image reduces to 50px
- [ ] All text readable

---

### Test 4: Consultants Page

**Desktop (1920px+)**
- [ ] Header title on LEFT
- [ ] "Become Consultant" button on RIGHT

**Mobile (375px)**
- [ ] Title and button stack vertically
- [ ] Both take full width
- [ ] Button properly sized

**Consultant Cards**
- [ ] Desktop: 3 cards per row
- [ ] Tablet (768px): 2 cards per row
- [ ] Mobile (375px): 1 card per row
- [ ] Cards remain readable at all sizes

---

### Test 5: Button Groups (Category Filters)

**Desktop (1920px+)**
- [ ] All buttons in single horizontal row
- [ ] "All Products" button and categories visible
- [ ] Active button highlighted in green
- [ ] Clicking button changes active state

**Tablet (768px)**
- [ ] Buttons wrap to 2 rows with proper gaps
- [ ] Minimum width maintained for text visibility
- [ ] Active state still works

**Mobile (375px)**
- [ ] Buttons stack vertically (full-width)
- [ ] Each button full width of screen
- [ ] Active state still works
- [ ] Touch target ≥44px tall

---

### Test 6: Carousel/Hero Section

**Desktop (1920px+)**
- [ ] Full height carousel image
- [ ] Caption readable
- [ ] Text not cut off

**Tablet (768px)**
- [ ] Carousel reduced to 250px height
- [ ] Caption padding adjusted to 15px
- [ ] Text remains readable

**Mobile (375px)**
- [ ] Carousel at 200px height
- [ ] Caption padding 10px
- [ ] Font size reduced appropriately
- [ ] No text overflow

**Ultra-Small (320px)**
- [ ] Carousel at 150px
- [ ] Text still visible
- [ ] No horizontal scrollbar

---

### Test 7: Touch Interaction

**On Physical Mobile Device**
- [ ] All buttons easily tappable (≥44px area)
- [ ] Dropdowns work with touch
- [ ] Links respond to tap
- [ ] No accidental double-taps needed
- [ ] Hover states work on touch

---

### Test 8: Text Scaling

**All Breakpoints - Verify:**
- [ ] Display-4 headings scale properly
- [ ] Body text remains readable
- [ ] Small text not too tiny
- [ ] No text cut off or hidden

| Breakpoint | Display-4 | Display-5 | Body Text |
|-----------|----------|----------|-----------|
| 1920px | 4rem | 3.5rem | 1rem |
| 768px | 2.2rem | 1.6rem | 1rem |
| 576px | 1.75rem | 1.25rem | 0.95rem |
| 360px | 1.5rem | 1.1rem | 0.9rem |

---

### Test 9: Images and Icons

**All Devices**
- [ ] Product images display at correct size
- [ ] Placeholder SVG appears if external image fails
- [ ] Icons scale properly
- [ ] Avatar images display correctly

---

### Test 10: Forms and Inputs

**Marketplace Add Product Form** (if implemented)
- [ ] Form fields stack on mobile
- [ ] Input fields full-width on mobile
- [ ] Labels above inputs on mobile
- [ ] Submit button full-width on mobile

---

## Automated Checks

### Browser DevTools Mobile View
```
Devices to test:
✅ iPhone 12 (390x844)
✅ iPhone SE (375x667)
✅ Pixel 4 (412x891)
✅ iPad (768x1024)
✅ iPad Pro (1024x1366)
✅ Desktop (1920x1080)
```

### Keyboard Navigation
- [ ] Tab through all buttons/links
- [ ] Enter/Space activates buttons
- [ ] Escape closes modals/dropdowns
- [ ] No focus traps

---

## Common Issues to Check

| Issue | Check |
|-------|-------|
| Text cut off | Scroll horizontally - shouldn't be possible |
| Buttons unclickable | Try on 320px screen |
| Images distorted | Check `object-fit: cover` applies |
| Menu broken | Test on 375px with DevTools |
| Spacing too tight | Check padding at different breakpoints |
| Text too small | Try on 320px screen |
| Dropdown hidden | Check `z-index` on mobile |

---

## Success Criteria

✅ **All Tests Pass When:**
1. No horizontal scrollbar at any breakpoint
2. All text readable without zooming (mobile)
3. All buttons clickable (44px+ touch area)
4. Menu collapses/expands properly
5. Images scale correctly
6. Spacing looks balanced
7. Font sizes appropriate for screen
8. No overlapping elements
9. Forms stack properly
10. Navigation works smoothly

---

## Troubleshooting

**Issue: Button group not wrapping**
- [ ] Clear browser cache (Ctrl+Shift+Delete)
- [ ] Hard refresh CSS (Ctrl+Shift+R)
- [ ] Check CSS file was saved correctly

**Issue: Navbar dropdown not opening on mobile**
- [ ] Ensure JavaScript enabled
- [ ] Check main.js loaded (F12 → Network tab)
- [ ] Verify Bootstrap JS is loaded

**Issue: Text cut off**
- [ ] Check viewport meta tag in base.html
- [ ] Verify media queries in style.css
- [ ] Test on actual device (not just DevTools)

**Issue: Images not showing**
- [ ] Check placeholder.svg exists in `static/images/`
- [ ] Verify image URL is valid
- [ ] Check browser console for errors (F12)

---

## Performance Testing

### Lighthouse Audit
1. Press F12 → Lighthouse tab
2. Generate report (Mobile)
3. Check:
   - [ ] Performance > 80
   - [ ] Accessibility > 80
   - [ ] Best Practices > 80
   - [ ] SEO > 80

### Mobile Performance
- [ ] Page loads < 3 seconds on 4G
- [ ] Responsive interactions immediate
- [ ] No layout shift while loading
- [ ] Smooth scrolling (60fps)

---

## Sign-Off

Once all tests pass:

✅ Date tested: _________  
✅ Tester name: _________  
✅ Device(s) tested: _________  
✅ Browser(s) tested: _________  
✅ Issues found: ☐ None ☐ Minor ☐ Major  

**Status**: ✅ Ready for production

---
