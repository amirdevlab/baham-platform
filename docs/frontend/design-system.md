# BaHam Charity Platform — UI/UX & Design System Specification

**Document Status:** Active Design Standard (Aligned with Software Engineering Course Principles)  
**Target Stack:** Next.js (App Router) + React + TypeScript + Tailwind CSS  
**Direction & Locale:** RTL (`dir="rtl"`), Persian (`lang="fa"`), Jalali Calendar, IRR/Toman Currency  
**Reference:** Course Modules 6–14 (UI/UX Fundamentals, Layouts, Colors, Typography, Design Systems & Wireframing)

---

## 1. Mission Statement (بیانیه مأموریت)

> پلتفرم «باهم» یک سامانه شفاف، قابل اعتماد و کاربرپسند در حوزه نیکوکاری و تعاون است که خیرین، داوطلبان و سازمان‌های خیریه را به هم متصل می‌کند و امکان مشارکت مالی و غیرمالی، اشتراک دانش و مشاهده‌ی گزارش‌های شفافیت مالی و عملکردی را به‌صورت یکپارچه و مبتنی بر تجربه کاربری ساده فراهم می‌سازد.

---

## 2. User Personas (پرسونای کاربران اصلی)

| Persona | Primary Goal | Main Pain Points | Key Modules Used |
|---|---|---|---|
| **خیر (Donor)** | اطمینان از محل هزینه کرد کمک‌ها و پرداخت سریع | عدم شفافیت مالی، پیچیدگی فرم‌های پرداخت | `donations`, `reports`, `cooperative` |
| **داوطلب / نویسنده تجربه** | ثبت مهارت‌ها، کمک غیرمالی و اشتراک تجربیات | نبود بستر متمرکز و فرآیند طولانی بررسی محتوا | `smart-charity`, `knowledge`, `accounts` |
| **نماینده سازمان خیریه** | مدیریت پروفایل سازمان و دریافت اطلاعیه‌های هدفمند | دسترسی پراکنده به نامه‌ها و گزارش‌های سازمانی | `charity-ecosystem`, `reports` |
| **کارشناس / مدیر (Staff)** | بررسی و تأیید محتوا، انتشار گزارش‌های شفافیت و مدیریت آمار | نیاز به داشبورد عملیاتی دقیق و دسترسی‌های تفکیک‌شده | `(staff)` across all modules |

---

## 3. Golden Paths & Information Architecture (مسیرهای طلایی کاربر)

ساختار صفحات در Next.js App Router به ۴ گروه اصلی تقسیم می‌شود:

- **`(public)`:** صفحات عمومی (خانه، تعاونی، خیریه‌ها، دانش، گزارش‌های شفافیت و اطلاعیه‌های عمومی) — مبتنی بر Server Components برای سئو.
- **`(auth)`:** ورود، ثبت‌نام، تأیید شماره موبایل (OTP) و بازیابی رمز عبور.
- **`(dashboard)`:** داشبورد یکپارچه کاربر (تاریخچه کمک‌ها، بوک‌مارک‌های دانش، اطلاعیه‌های هدفمند، پروفایل سازمان).
- **`(staff)`:** پنل عملیاتی ادمین و کارشناسان (صف بررسی محتوا، انتشار گزارش و آمار، مدیریت سازمان‌ها).

**نمونه مسیرهای طلایی (Golden Paths):**
1. **مشاهده شفافیت ← مشارکت مالی:** `Home` → `Reports / Statistics` → `Donations` → `Payment Result`.
2. **دریافت اطلاعیه هدفمند سازمانی:** `Auth (Login)` → `Dashboard` → `My Announcements` → `Mark as Read`.
3. **اشتراک تجربه در ماژول دانش:** `Auth` → `Dashboard` → `My Content (Create)` → `Pending Review` → `Published`.

---

## 4. Design Style (سبک طراحی)

- **سبک انتخابی:** **Modern Design** (ترکیب متعادل Flat و Material Design).
- **دلیل انتخاب:**
  - پرهیز از شلوغی بصری و پیچیدگی پیاده‌سازی **Skeuomorphism**.
  - پرهیز از ضعف کنتراست و نامفهوم بودن دکمه‌ها در **Neumorphism**.
  - استفاده از لایه‌بندی نرم روی محور Z (سایه‌های بسیار ملایم) برای ایجاد سلسله‌مراتب بصری شفاف و ایجاد حس اعتماد.

---

## 5. Grid System, Spacing & Scanning Patterns (گرید و فاصله‌گذاری)

- **سیستم گرید ۸ نقطه‌ای (8-Point Grid):** تمام `padding`، `margin` و `gap`ها مضرب `8px` هستند (در Tailwind کلاس‌های مضرب ۲: `p-2`=`8px`، `p-4`=`16px`، `p-6`=`24px`، `p-8`=`32px`).
- **گرید ۱۲ ستونه (12-Column Fluid Grid):** در دسکتاپ برای چیدمان کارت‌ها، داشبوردها و باکس‌های آماری.
- **محدودیت عرض متن (Line Length):** در صفحات متنی (مقالات دانش و شرح گزارش‌ها) عرض بلوک متن اصلی نباید از **۸ ستون** (یا `max-w-prose` / ~۶۵ کاراکتر) بیشتر شود.
- **الگوهای اسکن چشم کاربر:**
  - **Z-Pattern:** در صفحه اصلی (Hero Section + باکس‌های آماری شفافیت + دکمه‌های CTA).
  - **F-Pattern:** در لیست اطلاعیه‌ها، مقالات دانش و جداول گزارش‌های مالی.

---

## 6. Color System & 60-30-10 Rule (پالت رنگ و دسترس‌پذیری)

### 6.1 نسبت توزیع رنگ (Golden Ratio 60/30/10)
- **۶۰٪ خنثی و پس‌زمینه (Whitespace):** سفید و خاکستری بسیار روشن برای تنفس بصری و خوانایی بالا.
- **۳۰٪ رنگ اصلی برند (Primary):** آبیِ متمایل به نفتی (نماد اعتماد، شفافیت مالی و حرفه‌ای‌بودن).
- **۱۰٪ رنگ تاکیدی (Accent / CTA):** سبزِ آرام یا فیروزه‌ای (نماد رشد، پایداری و کار خیر) برای دکمه‌های اصلی با تکیه بر **Von Restorff Isolation Effect**.

### 6.2 Design Tokens (مقادیر رنگ)

| Token Name | Hex Value | Usage |
|---|---|---|
| `--color-bg-canvas` | `#F8FAFC` | پس‌زمینه اصلی صفحات |
| `--color-bg-surface` | `#FFFFFF` | پس‌زمینه کارت‌ها، مودال‌ها و فرم‌ها |
| `--color-border-subtle` | `#E2E8F0` | خطوط جداکننده نرم |
| `--color-text-primary` | `#1E293B` | متن اصلی (پرهیز از مشکی خالص `#000000`) |
| `--color-text-secondary` | `#475569` | توضیحات، زیرتیترها و متادیتا |
| `--color-primary` | `#1D4ED8` | لینک‌ها، تیترهای تاکیدی و المان‌های اصلی برند |
| `--color-primary-hover` | `#1E40AF` | حالت Hover دکمه‌های اصلی |
| `--color-accent` | `#059669` | دکمه‌های اقدام اصلی (کمک مالی / مشارکت) |
| `--color-state-success` | `#16A34A` | وضعیت موفق / تأییدشده |
| `--color-state-warning` | `#D97706` | وضعیت هشدار / در انتظار بررسی |
| `--color-state-error` | `#DC2626` | وضعیت خطا / ردشده |
| `--color-state-neutral` | `#64748B` | وضعیت غیرفعال / خنثی |

### 6.3 سایه‌ها و گرادیان‌ها
- **سایه کارت‌ها:** پرهیز از سایه مشکی خالص و استفاده از سایه بسیار نرم هم‌خانواده با رنگ اصلی (`rgba(30, 41, 59, 0.06)`).
- **گرادیان دکمه‌های CTA:** در صورت نیاز، گرادیان ملایم دو رنگ با زاویه `45deg` در همان طیف رنگی.

---

## 7. Typography (تایپوگرافی)

- **فونت اصلی:** `Vazirmatn` (Sans-Serif فارسی، خوانا در نمایشگرهای دیجیتال با تنوع وزن کامل).
- **پرهیز از `justify`:** تمامی متون فارسی به‌صورت `text-start` (راست‌چین) تنظیم می‌شوند تا فاصله بین کلمات نامنظم نشود.
- **حداکثر وزن‌های مجاز:** `400` (Regular)، `500` (Medium)، `700` (Bold).

| Style Name | Size | Weight | Line Height | Usage |
|---|---|---|---|---|
| `H1` | `2rem` (`32px`) | `700` | `1.3` | تیتر اصلی صفحه |
| `H2` | `1.5rem` (`24px`) | `700` | `1.35` | تیتر بخش‌ها |
| `H3` | `1.25rem` (`20px`) | `500` | `1.4` | تیتر کارت‌ها |
| `Body` | `1rem` (`16px`) | `400` | `1.7` | متن اصلی و پاراگراف‌ها |
| `Label / Button` | `0.875rem` (`14px`) | `500` | `1.5` | برچسب فرم‌ها و دکمه‌ها |
| `Caption` | `0.75rem` (`12px`) | `400` | `1.5` | تاریخ، متادیتا و یادداشت‌های کوچک |

---

## 8. UX Perception Laws Applied (قوانین ادراک بصری و UX)

- **Rule of Proximity & Similarity:** کارت‌های آماری، فیلترها و فیلدهای مرتبط در فرم‌ها با فاصله‌گذاری نزدیک و ظاهر یکسان گروه‌بندی می‌شوند.
- **Hick's Law & Miller's Law:** تعداد گزینه‌های منوی اصلی ناوبری و تب‌های داشبورد بین **۵ تا ۷ مورد** محدود می‌شود تا بار شناختی کاربر کم بماند.
- **Von Restorff Isolation Effect:** تنها مهم‌ترین اقدام هر صفحه (مثلاً «ثبت کمک مالی» یا «تأیید و انتشار») با رنگ تاکیدی متمایز نمایش داده می‌شود.
- **Aesthetic Usability Effect:** رعایت دقیق گرید، فونت استاندارد و فضای منفی باعث افزایش اعتماد کاربران به شفافیت مالی پلتفرم می‌شود.
- **Atomic Design:** ساخت کامپوننت‌های پایه (`Button`, `Input`, `Badge`, `Card`, `Modal`, `Table`) بر اساس Design Tokenها قبل از ترکیب آن‌ها در صفحات.

---

## 9. Ready-to-Use Tailwind v4 / CSS Tokens (`globals.css`)

```css
@import "tailwindcss";

@theme {
  --font-sans: var(--font-vazirmatn), "Vazirmatn", sans-serif;

  --color-canvas: #f8fafc;
  --color-surface: #ffffff;
  --color-border-subtle: #e2e8f0;
  --color-text-primary: #1e293b;
  --color-text-secondary: #475569;

  --color-primary: #1d4ed8;
  --color-primary-hover: #1e40af;
  --color-accent: #059669;

  --color-success: #16a34a;
  --color-warning: #d97706;
  --color-error: #dc2626;
  --color-neutral: #64748b;
}

html {
  direction: rtl;
  font-family: var(--font-sans);
  background-color: var(--color-canvas);
  color: var(--color-text-primary);
}
```

---

## 10. Traceability Matrix (جدول انطباق با سرفصل‌های درس برای گزارش)

| Course Principle / Module | How It Is Applied in BaHam Frontend |
|---|---|
| **Module 6 — Perception & UX Laws** | Hick's/Miller's Law in navigation (5–7 items), Proximity/Similarity in cards, Von Restorff on CTA buttons |
| **Module 7 — 8-Point & 12-Col Grid** | Tailwind spacing scale (multiples of `8px`), 12-column desktop layout, max 8-column reading width |
| **Module 8 — Color Psychology & WCAG** | 60-30-10 rule, Blue/Green trust palette, `#1E293B` instead of `#000000`, semantic system states |
| **Module 9 — Typography** | Single Persian sans-serif (`Vazirmatn`), 3 weights, fixed size scale, `text-start` instead of `justify` |
| **Module 10 — Design Styles** | Modern Design (balanced Flat + subtle Z-axis Material elevation) |
| **Module 11 — Design Systems** | Centralized Design Tokens (`globals.css`), Atomic Design reusable UI primitives in `components/ui/` |
| **Module 13 — Research & Wireframing** | Mission Statement, 4 User Personas, Golden Paths, Mobile-First responsive layout |
