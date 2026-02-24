# Design System Documentation

## Overview

Premium SaaS design system for AI Teacher Assistant built with Tailwind CSS and Next.js.

---

## Color Palette

### Primary (Indigo)
```
primary-50:  #eef2ff
primary-100: #e0e7ff
primary-200: #c7d2fe
primary-300: #a5b4fc
primary-400: #818cf8
primary-500: #6366f1
primary-600: #4f46e5 (Main)
primary-700: #4338ca
primary-800: #3730a3
primary-900: #312e81
```

### Secondary (Purple)
```
secondary-50:  #faf5ff
secondary-100: #f3e8ff
secondary-200: #e9d5ff
secondary-300: #d8b4fe
secondary-400: #c084fc
secondary-500: #a855f7
secondary-600: #9333ea (Main)
secondary-700: #7e22ce
secondary-800: #6b21a8
secondary-900: #581c87
```

### Grayscale
```
gray-50:  #f9fafb (Background)
gray-100: #f3f4f6
gray-200: #e5e7eb
gray-300: #d1d5db
gray-400: #9ca3af
gray-500: #6b7280
gray-600: #4b5563
gray-700: #374151
gray-800: #1f2937
gray-900: #111827 (Text)
```

---

## Typography

### Font Family
- **Primary**: Inter (Google Font)
- **Fallback**: system-ui, sans-serif

### Font Sizes
```
text-xs:   0.75rem  (12px)
text-sm:   0.875rem (14px)
text-base: 1rem     (16px)
text-lg:   1.125rem (18px)
text-xl:   1.25rem  (20px)
text-2xl:  1.5rem   (24px)
text-3xl:  1.875rem (30px)
text-4xl:  2.25rem  (36px)
text-5xl:  3rem     (48px)
text-6xl:  3.75rem  (60px)
```

### Font Weights
```
font-normal:    400
font-medium:    500
font-semibold:  600
font-bold:      700
```

---

## Spacing System

### Base Unit: 0.25rem (4px)

```
0:   0px
1:   4px
2:   8px
3:   12px
4:   16px
5:   20px
6:   24px
8:   32px
10:  40px
12:  48px
16:  64px
20:  80px
24:  96px
```

---

## Shadows

### Soft Shadows
```css
shadow-soft:    0 2px 8px 0 rgba(0, 0, 0, 0.05)
shadow-soft-lg: 0 4px 16px 0 rgba(0, 0, 0, 0.08)
shadow-soft-xl: 0 8px 24px 0 rgba(0, 0, 0, 0.12)
```

### Usage
- Cards: `shadow-soft`
- Hover states: `shadow-soft-lg`
- Modals: `shadow-soft-xl`

---

## Border Radius

```
rounded-lg:  0.5rem  (8px)
rounded-xl:  1rem    (16px)
rounded-2xl: 1.5rem  (24px)
rounded-full: 9999px
```

---

## Components

### Button

**Variants:**
- `primary` - Main actions (indigo)
- `secondary` - Secondary actions (purple)
- `outline` - Tertiary actions
- `ghost` - Minimal actions
- `danger` - Destructive actions

**Sizes:**
- `sm` - Small (px-3 py-1.5)
- `md` - Medium (px-4 py-2)
- `lg` - Large (px-6 py-3)

**Usage:**
```tsx
import Button from '@/components/ui/Button'

<Button variant="primary" size="md">
  Click Me
</Button>

<Button variant="outline" isLoading>
  Loading...
</Button>
```

---

### Card

**Props:**
- `padding`: 'none' | 'sm' | 'md' | 'lg'
- `hover`: boolean (adds hover effect)

**Sub-components:**
- `CardHeader`
- `CardTitle`
- `CardDescription`
- `CardContent`
- `CardFooter`

**Usage:**
```tsx
import Card, { CardTitle, CardContent } from '@/components/ui/Card'

<Card hover padding="lg">
  <CardTitle>Title</CardTitle>
  <CardContent>Content here</CardContent>
</Card>
```

---

### Input

**Props:**
- `label`: string
- `error`: string
- `helperText`: string
- `icon`: ReactNode

**Usage:**
```tsx
import Input from '@/components/ui/Input'

<Input
  label="Email"
  type="email"
  placeholder="Enter your email"
  error="Invalid email"
/>
```

---

### Textarea

**Props:**
- `label`: string
- `error`: string
- `helperText`: string
- `rows`: number

**Usage:**
```tsx
import Textarea from '@/components/ui/Textarea'

<Textarea
  label="Description"
  rows={4}
  placeholder="Enter description"
/>
```

---

### Modal

**Props:**
- `isOpen`: boolean
- `onClose`: () => void
- `title`: string
- `size`: 'sm' | 'md' | 'lg' | 'xl'

**Usage:**
```tsx
import Modal, { ModalFooter } from '@/components/ui/Modal'

<Modal isOpen={isOpen} onClose={handleClose} title="Modal Title">
  <p>Modal content</p>
  <ModalFooter>
    <Button onClick={handleClose}>Close</Button>
  </ModalFooter>
</Modal>
```

---

### Loading Spinner

**Sizes:**
- `sm` - 16px
- `md` - 32px
- `lg` - 48px

**Usage:**
```tsx
import LoadingSpinner, { PageLoader } from '@/components/ui/LoadingSpinner'

<LoadingSpinner size="md" />

// Full page loader
<PageLoader />
```

---

### Page Container

**Props:**
- `maxWidth`: 'sm' | 'md' | 'lg' | 'xl' | '2xl' | 'full'

**Usage:**
```tsx
import PageContainer, { PageHeader } from '@/components/ui/PageContainer'

<PageContainer maxWidth="2xl">
  <PageHeader
    title="Dashboard"
    description="Welcome back"
    action={<Button>Action</Button>}
  />
  {/* Page content */}
</PageContainer>
```

---

## Layout Components

### Dashboard Layout

**Features:**
- Responsive sidebar
- Top header bar
- Sticky navigation
- Mobile menu support

**Usage:**
```tsx
import DashboardLayout from '@/components/layout/DashboardLayout'

export default function Page() {
  return (
    <DashboardLayout>
      {/* Page content */}
    </DashboardLayout>
  )
}
```

---

## Best Practices

### 1. Consistent Spacing
Use the spacing scale (4px increments):
```tsx
// Good
<div className="p-6 mb-8">

// Avoid
<div className="p-5 mb-7">
```

### 2. Color Usage
- Primary: Main actions, links
- Secondary: Accents, highlights
- Gray: Text, borders, backgrounds

### 3. Typography Hierarchy
```tsx
<h1 className="text-3xl font-bold">     // Page title
<h2 className="text-2xl font-semibold"> // Section title
<h3 className="text-lg font-semibold">  // Card title
<p className="text-base">               // Body text
<p className="text-sm text-gray-600">   // Helper text
```

### 4. Interactive States
Always include hover, focus, and active states:
```tsx
<button className="
  bg-primary-600 
  hover:bg-primary-700 
  focus:ring-2 focus:ring-primary-500
  active:bg-primary-800
">
```

### 5. Responsive Design
Mobile-first approach:
```tsx
<div className="
  grid 
  grid-cols-1 
  md:grid-cols-2 
  lg:grid-cols-4 
  gap-6
">
```

---

## Accessibility

### Focus States
All interactive elements have visible focus states:
```tsx
focus:outline-none focus:ring-2 focus:ring-primary-500
```

### Color Contrast
- Text on white: minimum 4.5:1 ratio
- Primary buttons: WCAG AA compliant

### Keyboard Navigation
- Tab order follows visual order
- All actions accessible via keyboard

---

## Animation

### Transitions
```tsx
transition-all duration-200  // Standard
transition-colors duration-200  // Color changes only
```

### Hover Effects
```tsx
hover:shadow-soft-lg  // Cards
hover:bg-gray-50      // Buttons
hover:scale-105       // Icons (subtle)
```

---

## Icons

Using Heroicons (outline style):
```tsx
<svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="..." />
</svg>
```

**Sizes:**
- Small: w-4 h-4 (16px)
- Medium: w-5 h-5 (20px)
- Large: w-6 h-6 (24px)

---

## Quick Reference

### Common Patterns

**Card with hover:**
```tsx
<Card hover padding="lg">
  <CardTitle>Title</CardTitle>
  <CardContent>Content</CardContent>
</Card>
```

**Form field:**
```tsx
<Input
  label="Field Label"
  placeholder="Enter value"
  error={errors.field}
/>
```

**Action button:**
```tsx
<Button variant="primary" size="md">
  Save Changes
</Button>
```

**Page layout:**
```tsx
<DashboardLayout>
  <PageContainer>
    <PageHeader title="Page Title" />
    {/* Content */}
  </PageContainer>
</DashboardLayout>
```

---

## Resources

- **Tailwind CSS**: https://tailwindcss.com/docs
- **Heroicons**: https://heroicons.com/
- **Google Fonts**: https://fonts.google.com/specimen/Inter

---

**Design System Version**: 1.0.0
**Last Updated**: 2024