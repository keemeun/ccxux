# 공통 - 플리마켓 Design Asset (Figma)

Figma 공통 Design Asset에서 추출한 디자인 시스템 토큰입니다.

**출처:** [공통 - 플리마켓_공통 Design Asset](https://www.figma.com/design/jAzwY7ea23XsgiZpzrd5Tz/-%EA%B3%B5%ED%86%B5--%ED%94%8C%EB%A6%AC%EB%A7%88%EC%BC%93_%EA%B3%B5%ED%86%B5-Design-Asset?node-id=39-348) (node-id: 39-348)

---

## 1. Spacing (Layout)

| Token (Figma) | Value | 용도 |
| --- | --- | --- |
| `spacing/3xs` · `var(--layout-spacing-3xs)` | 4px | 최소 간격 |
| `spacing/2xs` · `var(--layout-spacing-2xs)` | 6px | |
| `spacing/xs` · `var(--layout-spacing-xs)` | 8px | |
| `spacing/m` · `var(--layout-spacing-m)` | 12px | |
| `spacing/l` · `var(--layout-spacing-l)` | 16px | |
| `spacing/xl` · `var(--layout-spacing-xl)` | 20px | |

## 2. Radius

| Token (Figma) | Value | 용도 |
| --- | --- | --- |
| `var(--radius-xs)` | 6px | 작은 요소 (태그, 뱃지 등) |
| `var(--radius-s)` | 8px | 버튼, 입력 필드 등 |
| `var(--radius-m)` | 12px | 카드, 모달 등 |
| `var(--radius-l)` | 16px | 큰 패널 등 |
| `var(--radius-full)` | 999px | 원형·필 스타일 |

## 3. Typography

기본 폰트: **Apple SD Gothic Neo**  
기본 자간: **-0.4px** (`letterSpacing/default`)

| Token / 스타일 | Size | Line Height | Weight |
| --- | --- | --- | --- |
| `heading/xSmall` (600) | 18px | 24px | 600 |
| `label/medium` (600) | 16px | 21px | 600 |
| `label/small` (400) | 15px | 20px | 400 |
| `label/xSmall` (600) | 14px | 19px | 600 |
| `detail/medium` (600) | 12px | 16px | 600 |

## 4. Color - 플리마켓 전용

| Token | Hex | 용도 |
| --- | --- | --- |
| `color/specific/marketBrand` | `#3052ff` | 플리마켓 브랜드 강조 |
| `color/specific/marketGrayRaised1` | `#f5f6f7` | 플리마켓 영역 raised 배경 |
| `color/specific/marketBackground` | `#ffffff` | 플리마켓 기본 배경 |

## 5. CSS 변수 예시

```css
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

/* Typography */
--typography-letter-spacing-default: -0.4px;
--typography-font-family-default: "Apple SD Gothic Neo", sans-serif;
--typography-font-size-label-medium: 16px;
--typography-line-height-label-medium: 21px;
--typography-font-size-label-small: 15px;
--typography-line-height-label-small: 20px;
--typography-font-size-label-x-small: 14px;
--typography-line-height-label-x-small: 19px;

/* Color - 플리마켓 */
--color-specific-marketBrand: #3052ff;
--color-specific-marketGrayRaised1: #f5f6f7;
--color-specific-marketBackground: #ffffff;
```
