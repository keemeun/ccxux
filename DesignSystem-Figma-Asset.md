# 플리마켓 공통 Design Asset — 디자인 시스템

Figma 파일에서 추출한 디자인 토큰입니다.

**출처:** [공통 - 플리마켓_공통 Design Asset](https://www.figma.com/design/jAzwY7ea23XsgiZpzrd5Tz/-%EA%B3%B5%ED%86%B5--%ED%94%8C%EB%A6%AC%EB%A7%88%EC%BC%93_%EA%B3%B5%ED%86%B5-Design-Asset?node-id=39-348)  
**Node ID:** 39-348

---

## 1. Typography

### 1.1 기본 설정

| Token | Value |
| --- | --- |
| `fontFamily/default` · `var(--typography-font-family-default)` | Apple SD Gothic Neo |
| `letterSpacing/default` · `var(--typography-letter-spacing-default)` | -0.4px |

### 1.2 Font Weights

| Token | Value |
| --- | --- |
| `fontWeight/400` · `var(--typography-font-weight-400)` | 400 (Regular) |
| `fontWeight/600` · `var(--typography-font-weight-600)` | 600 (SemiBold) |

### 1.3 Type Styles

#### Heading

| Style Token | Size | Line Height | Weight |
| --- | --- | --- | --- |
| `heading/xSmall/600` | 18px | 24px | 600 |

- `fontSize/heading/xSmall`: 18  
- `lineHeight/heading/xSmall`: 24  

#### Label

| Style Token | Size | Line Height | Weight |
| --- | --- | --- | --- |
| `label/medium/600` | 16px | 21px | 600 |
| `label/small/400` | 15px | 20px | 400 |
| `label/xSmall/600` | 14px | 19px | 600 |

- Label medium: `var(--typography-font-size-label-medium)`, `var(--typography-line-height-label-medium)`  
- Label small: `var(--typography-font-size-label-small)`, `var(--typography-line-height-label-small)`  
- Label xSmall: `var(--typography-font-size-label-x-small)`, `var(--typography-line-height-label-x-small)`  

#### Detail

| Style Token | Size | Line Height | Weight |
| --- | --- | --- | --- |
| `detail/medium/600` | 12px | 16px | 600 |

- `fontSize/detail/medium`: 12  
- `lineHeight/detail/medium`: 16  

---

## 2. Spacing (Layout)

| Token | Value | CSS Var |
| --- | --- | --- |
| 3xs | 4px | `var(--layout-spacing-3xs)` |
| 2xs | 6px | `var(--layout-spacing-2xs)` |
| xs | 8px | `var(--layout-spacing-xs)` |
| m | 12px | `var(--layout-spacing-m)` |
| l | 16px | `var(--layout-spacing-l)` |
| xl | 20px | `var(--layout-spacing-xl)` |

- Figma: `spacing/3xs`, `spacing/xl` 등

---

## 3. Radius

| Token | Value | CSS Var |
| --- | --- | --- |
| xs | 6px | `var(--radius-xs)` |
| s | 8px | `var(--radius-s)` |
| m | 12px | `var(--radius-m)` |
| l | 16px | `var(--radius-l)` |
| full | 999px | `var(--radius-full)` |

---

## 4. Color

### 4.1 Neutral

#### Foreground

| Token | Hex |
| --- | --- |
| `neutral/foreground/default` | `#000000` |
| `neutral/foreground/subtle/1` | `#2e2e2e` |
| `neutral/foreground/inverted/default` | `#ffffff` |
| `neutral/foreground/decorative/1` | `#a3a3a3` |
| `neutral/foreground/static/white` | `#ffffff` |

#### Background

| Token | Hex |
| --- | --- |
| `neutral/background/raised/1` | `#f8f9fa` |
| `neutral/background/base/mobile` | `#f0f0f0` |

#### Stroke

| Token | Hex |
| --- | --- |
| `neutral/stroke/divider` | `#00000014` |
| `neutral/stroke/activated/2` | `#00000080` |

### 4.2 Primary

| Token | Hex |
| --- | --- |
| `primary/foreground/default` | `#03a94d` |
| `primary/foreground/subtle` | `#4fd88b` |
| `primary/background/subtle/1` | `#e6f9ee` |
| `primary/stroke/default` | `#03a94d` |
| `primary/stroke/subtle` | `#d9f7e6` |

### 4.3 Secondary

| Token | Hex |
| --- | --- |
| `secondary/foreground/default` | `#3283fd` |
| `secondary/foreground/subtle` | `#70a8fe` |
| `secondary/background/subtle/1` | `#eaf3ff` |
| `secondary/stroke/default` | `#3283fd` |
| `secondary/stroke/subtle` | `#e0ecff` |

### 4.4 Function — Common

| Token | Hex |
| --- | --- |
| `function/common/negative/default` | `#f4361e` |
| `function/common/negative/subtle` | `#feebe8` |

### 4.5 플리마켓 전용 (Specific)

| Token | Hex | 용도 |
| --- | --- | --- |
| `color/specific/marketBrand` | `#3052ff` | 플리마켓 브랜드 |
| `color/specific/marketGrayRaised1` | `#f5f6f7` | Raised 배경 |
| `color/specific/marketBackground` | `#ffffff` | 기본 배경 |

---

## 5. CSS 변수 정의 (전체)

개발 시 그대로 사용할 수 있는 CSS 변수 모음입니다.

```css
:root {
  /* Typography */
  --typography-font-family-default: "Apple SD Gothic Neo", -apple-system, sans-serif;
  --typography-letter-spacing-default: -0.4px;
  --typography-font-weight-400: 400;
  --typography-font-weight-600: 600;
  --typography-font-size-label-medium: 16px;
  --typography-line-height-label-medium: 21px;
  --typography-font-size-label-small: 15px;
  --typography-line-height-label-small: 20px;
  --typography-font-size-label-x-small: 14px;
  --typography-line-height-label-x-small: 19px;

  /* Spacing */
  --layout-spacing-3xs: 4px;
  --layout-spacing-2xs: 6px;
  --layout-spacing-xs: 8px;
  --layout-spacing-m: 12px;
  --layout-spacing-l: 16px;
  --layout-spacing-xl: 20px;

  /* Radius */
  --radius-xs: 6px;
  --radius-s: 8px;
  --radius-m: 12px;
  --radius-l: 16px;
  --radius-full: 999px;

  /* Color - Neutral */
  --color-neutral-foreground-default: #000000;
  --neutral-foreground-subtle-1: #2e2e2e;
  --neutral-foreground-inverted-default: #ffffff;
  --neutral-foreground-decorative-1: #a3a3a3;
  --neutral-background-raised-1: #f8f9fa;
  --neutral-background-base-mobile: #f0f0f0;
  --neutral-stroke-divider: #00000014;
  --neutral-stroke-activated-2: #00000080;

  /* Color - Primary */
  --primary-foreground-default: #03a94d;
  --primary-foreground-subtle: #4fd88b;
  --primary-background-subtle-1: #e6f9ee;
  --primary-stroke-default: #03a94d;
  --primary-stroke-subtle: #d9f7e6;

  /* Color - Secondary */
  --secondary-foreground-default: #3283fd;
  --secondary-foreground-subtle: #70a8fe;
  --secondary-background-subtle-1: #eaf3ff;
  --secondary-stroke-default: #3283fd;
  --secondary-stroke-subtle: #e0ecff;

  /* Color - Function */
  --function-common-negative-default: #f4361e;
  --function-common-negative-subtle: #feebe8;

  /* Color - 플리마켓 Specific */
  --color-specific-marketBrand: #3052ff;
  --color-specific-marketGrayRaised1: #f5f6f7;
  --color-specific-marketBackground: #ffffff;
}
```

---

## 6. 토큰 요약표 (Figma → 값)

| Figma Token | Value |
| --- | --- |
| letterSpacing/default | -0.4px |
| fontSize/heading/xSmall | 18 |
| lineHeight/heading/xSmall | 24 |
| fontSize/detail/medium | 12 |
| lineHeight/detail/medium | 16 |
| spacing/3xs | 4 |
| spacing/xl | 20 |
| var(--radius-m) | 12 |
| var(--radius-s) | 8 |
| var(--radius-xs) | 6 |
| var(--radius-full) | 999 |
| var(--radius-l) | 16 |
| color/specific/marketBrand | #3052ff |
| color/specific/marketGrayRaised1 | #f5f6f7 |
| color/specific/marketBackground | #ffffff |
| neutral/foreground/default | #000000 |
| neutral/foreground/subtle/1 | #2e2e2e |
| neutral/foreground/inverted/default | #ffffff |
| neutral/foreground/decorative/1 | #a3a3a3 |
| neutral/background/raised/1 | #f8f9fa |
| neutral/background/base/mobile | #f0f0f0 |
| primary/foreground/default | #03a94d |
| primary/foreground/subtle | #4fd88b |
| primary/background/subtle/1 | #e6f9ee |
| primary/stroke/default | #03a94d |
| primary/stroke/subtle | #d9f7e6 |
| secondary/foreground/default | #3283fd |
| secondary/foreground/subtle | #70a8fe |
| secondary/background/subtle/1 | #eaf3ff |
| secondary/stroke/default | #3283fd |
| secondary/stroke/subtle | #e0ecff |
| function/common/negative/default | #f4361e |
| function/common/negative/subtle | #feebe8 |
| neutral/stroke/divider | #00000014 |
| neutral/stroke/activated/2 | #00000080 |
