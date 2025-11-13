# CSS Media Queries Reference Guide

## Breakpoint Overview

```
┌─────────────────────────────────────────────────────────┐
│  Screen Size Ranges and Media Queries Used in AgriFarma  │
└─────────────────────────────────────────────────────────┘

Extra Large Desktop     Large Desktop      Medium (Tablet)   Small (Phone)   Extra Small
     ≥ 1200px         992px - 1199px     768px - 991px      576px - 767px    < 360px
                                    ↓                ↓              ↓              ↓
     No queries       @media (max-width: 991px) @media (max-width: 768px) @media (max-width: 360px)
     (default)        (navbar collapse)         (button stacking)        (extreme scaling)
```

---

## Responsive Styling Applied

### 1. **Navigation Bar**

#### Desktop (≥992px)
```css
/* All menu items visible horizontally */
.navbar-nav { display: flex; flex-direction: row; }
.nav-link { padding: normal; display: inline; }
/* Dropdown on hover */
```

#### Mobile (<992px)
```css
@media (max-width: 991px) {
    .navbar-nav {
        gap: 0.5rem;          /* Spacing between items */
    }
    .nav-link {
        padding-top: 0.75rem;
        padding-bottom: 0.75rem;
    }
    .dropdown-menu {
        background-color: rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
}
```

---

### 2. **Hero Carousel**

| Breakpoint | Height | Caption Padding |
|-----------|--------|-----------------|
| Desktop   | auto   | 30px            |
| Tablet    | 250px  | 15px            |
| Mobile    | 200px  | 10px            |
| Ultra SM  | 150px  | 10px            |

```css
/* Desktop (default) */
.carousel-caption { padding: 30px; }

@media (max-width: 768px) {
    .carousel-item img { height: 250px !important; }
    .carousel-caption { padding: 15px; }
}

@media (max-width: 576px) {
    .carousel-item img { height: 200px !important; }
    .carousel-caption { padding: 10px; }
}

@media (max-width: 360px) {
    .carousel-item img { height: 150px !important; }
}
```

---

### 3. **Button Groups (Category Filters)**

#### Desktop / Tablet (≥576px)
```css
.btn-group {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}
.btn-group .btn {
    flex: 1 1 auto;
    min-width: 120px;  /* Don't shrink below this */
    white-space: nowrap;
}
```

Visual Result:
```
[All Prod] [Seeds] [Fertilizers] [Tools] [Irrigation]
[Farming Supplies] [Pest Control] [Testing & Analysis]
```

#### Mobile (<576px)
```css
@media (max-width: 576px) {
    .btn-group {
        flex-direction: column;  /* Stack vertically */
    }
    .btn-group .btn {
        width: 100%;
        min-width: auto;
    }
}
```

Visual Result:
```
┌─────────────────┐
│  All Products   │
├─────────────────┤
│     Seeds       │
├─────────────────┤
│  Fertilizers    │
├─────────────────┤
│      Tools      │
└─────────────────┘
```

---

### 4. **Forum Card Layout**

#### Desktop (≥992px)
```css
.col-md-3 { flex: 0 0 25%; max-width: 25%; }   /* Author (3 cols) */
.col-md-9 { flex: 0 0 75%; max-width: 75%; }   /* Content (9 cols) */
.border-end { border-right: 1px solid #e0e0e0; }
```

Visual:
```
┌─ Author Info ─┬────────────── Post Content ──────────────┐
│               │                                             │
│   Avatar      │ Title: Best practices...                   │
│   Date        │ Category: [Crop Mgmt]                     │
│   Username    │                                             │
│   (3 cols)    │ Content preview text...                    │
│               │                                             │
└───────────────┴─────────────────────────────────────────────┘
```

#### Mobile (<576px)
```css
@media (max-width: 576px) {
    .col-md-3,
    .col-md-9 {
        flex-basis: 100%;
        max-width: 100%;
    }
    .border-end {
        border-right: none !important;
        border-bottom: 1px solid #e0e0e0;
        padding-bottom: 1rem;
        margin-bottom: 1rem !important;
    }
}
```

Visual:
```
┌───────────────────────────────────────────┐
│            Author Info                    │
│   ┌─────────────────────────────────────┐ │
│   │ Avatar | Date & Username            │ │
│   └─────────────────────────────────────┘ │
├───────────────────────────────────────────┤
│          Post Content                     │
│                                           │
│ Title: Best practices...                  │
│ Category: [Crop Mgmt]                    │
│ Content preview text...                   │
└───────────────────────────────────────────┘
```

---

### 5. **Heading Sizes**

#### Typography Scaling

```css
/* Desktop (≥768px) */
h1, .display-4 { font-size: 3.5rem; }
h2, .display-5 { font-size: 3rem; }

/* Tablet (≤768px) */
@media (max-width: 768px) {
    .display-4 { font-size: 2.2rem; }
    .display-5 { font-size: 1.6rem; }
}

/* Mobile (≤576px) */
@media (max-width: 576px) {
    .display-4 { font-size: 1.75rem; }
    .display-5 { font-size: 1.25rem; }
    h1 { font-size: 1.5rem; }
    h2 { font-size: 1.25rem; }
    h3 { font-size: 1.1rem; }
}

/* Extra Small (≤360px) */
@media (max-width: 360px) {
    .display-4 { font-size: 1.5rem; }
    h1 { font-size: 1.25rem; }
}
```

| Breakpoint | Display-4 | Display-5 | H1    | H2    |
|-----------|-----------|-----------|-------|-------|
| Desktop   | 3.5rem    | 3rem      | 2.5rem| 2rem  |
| Tablet    | 2.2rem    | 1.6rem    | 2rem  | 1.5rem|
| Mobile    | 1.75rem   | 1.25rem   | 1.5rem| 1.25rem|
| Ultra SM  | 1.5rem    | 1.1rem    | 1.25rem | 1rem |

---

### 6. **Product Cards Layout**

#### Desktop (≥768px)
```css
.product-card {
    flex: 0 0 33.333%;  /* 3 columns */
    max-width: 33.333%;
}
.product-image { height: 200px; }
```

```
┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│   Product   │ │   Product   │ │   Product   │
│     Card    │ │     Card    │ │     Card    │
│     1       │ │     2       │ │     3       │
└─────────────┘ └─────────────┘ └─────────────┘
```

#### Tablet (≤768px, >576px)
```css
.product-card {
    flex: 0 0 50%;  /* 2 columns */
    max-width: 50%;
}
```

```
┌──────────────────┐ ┌──────────────────┐
│   Product Card   │ │   Product Card   │
│        1         │ │        2         │
└──────────────────┘ └──────────────────┘
┌──────────────────┐ ┌──────────────────┐
│   Product Card   │ │   Product Card   │
│        3         │ │        4         │
└──────────────────┘ └──────────────────┘
```

#### Mobile (<576px)
```css
.product-card {
    flex: 0 0 100%;  /* 1 column */
    max-width: 100%;
}
.product-image { height: 150px; }
```

```
┌─────────────────────┐
│  Product Card 1     │
├─────────────────────┤
│  Product Card 2     │
├─────────────────────┤
│  Product Card 3     │
└─────────────────────┘
```

---

### 7. **Buttons and Badges**

#### Size Scaling

| Element | Desktop | Tablet | Mobile | Ultra-SM |
|---------|---------|--------|--------|----------|
| `.btn-lg` | 0.75rem pad | 0.75rem pad | 0.75rem pad | 0.5rem pad |
| `.btn-sm` | 0.25rem pad | 0.25rem pad | 0.35rem pad | 0.35rem pad |
| `.badge` | 0.5rem pad | 0.5rem pad | 0.35rem pad | 0.35rem pad |

```css
@media (max-width: 576px) {
    .badge {
        padding: 0.35rem 0.6rem;
        font-size: 0.75rem;  /* Smaller for mobile */
    }
    .btn-sm {
        padding: 0.35rem 0.75rem;
        font-size: 0.8rem;
    }
}
```

---

### 8. **Gap and Spacing**

#### Flex Gap Adjustments

```css
/* Desktop - Normal gaps */
.gap-3 { gap: 1rem; }

/* Mobile - Reduced gaps */
@media (max-width: 576px) {
    .gap-3 { gap: 0.75rem !important; }
    .row {
        margin-left: -6px;
        margin-right: -6px;
    }
    [class*="col-"] {
        padding-left: 6px;
        padding-right: 6px;
    }
}
```

---

### 9. **Container Padding**

```css
/* Desktop - Normal padding */
.container { padding-left: 15px; padding-right: 15px; }

/* Mobile - Reduced padding */
@media (max-width: 768px) {
    .container {
        padding-left: 12px;
        padding-right: 12px;
    }
}
```

---

### 10. **Images**

#### Product Images

```css
/* Always maintain aspect ratio and fit container */
.product-image img {
    max-width: 100%;
    max-height: 100%;
    object-fit: cover;  /* Fill container while maintaining ratio */
}

/* Fallback for missing images */
.product-image {
    background: #f3f4f6;
    display: flex;
    align-items: center;
    justify-content: center;
}

/* Heights */
@media (min-width: 769px) {
    .product-image { height: 200px; }
}
@media (max-width: 768px) and (min-width: 577px) {
    .product-image { height: 175px; }
}
@media (max-width: 576px) {
    .product-image { height: 150px; }
}
```

---

## Touch Target Sizes

All interactive elements maintain minimum 44x44px touch target on mobile:

```css
.btn {
    min-height: 44px;      /* iOS recommendation */
    min-width: 44px;
    padding: 0.75rem 1rem; /* Larger on mobile */
}

.nav-link {
    padding: 0.5rem 0.75rem;
    min-height: 44px;      /* Touch friendly */
    display: flex;
    align-items: center;
}
```

---

## Testing Media Queries in Browser

### Chrome DevTools
```
1. F12 → Toggle device toolbar (Ctrl+Shift+M)
2. Select device or enter custom width
3. Observe CSS changes at different breakpoints
```

### Key Widths to Test
- 1920px (Desktop)
- 1024px (Tablet landscape)
- 768px (Tablet portrait)
- 500px (Mobile)
- 375px (iPhone)
- 320px (Small phone)

---

## CSS Organization

The responsive CSS is organized as:

1. **Root variables** - Color scheme, spacing
2. **Default styles** - Desktop-first base
3. **General components** - Cards, buttons, etc.
4. **Navigation** - Navbar with mobile handler
5. **Responsive sections** - Organized by breakpoint
6. **Print styles** - Hiding UI elements
7. **Animations** - Keyframes and transitions

---

## Summary Table

| Feature | Desktop | Tablet | Mobile | Note |
|---------|---------|--------|--------|------|
| Navbar | Horizontal | Collapse | Hamburger | Auto-close on scroll |
| Buttons | Inline | Wrapped | Stacked | 44px+ touch targets |
| Cards | 3-col grid | 2-col grid | 1-col | Responsive margins |
| Text | Large | Medium | Small | Scales smoothly |
| Images | Full size | Scaled | Compact | object-fit: cover |
| Spacing | Normal | Reduced | Minimal | No wasted space |
| Carousel | Auto height | 250px | 200px | Scales down |
| Forms | Multi-col | Single-col | Full-width | Touch friendly |

---
