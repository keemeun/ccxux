# UX 원칙 · 토스 스타일 DSR 레이아웃

토스피드(toss.im/tossfeed/calculator/dsr) 스타일의 좌측 사이드바 + 우측 본문 레이아웃과, 기업별 적용 사례 탭 UI입니다.

## 실행 방법

```bash
cd toss-dsr-ui
npm install
npm run dev
```

브라우저에서 `http://localhost:5173` 으로 접속합니다.

## 구성

- **좌측 사이드바**: UX 원칙 목록. 클릭 시 해당 섹션으로 부드럽게 스크롤.
- **우측 본문**: 원칙 제목, 설명, 하단에 **기업별 적용 사례** 탭(Google / Uber / eBay).
- **탭**: 슬라이딩 인디케이터 + Framer Motion 페이드인.

## 데이터 구조

`src/data/principles.ts` 에서 원칙 데이터를 수정할 수 있습니다.

```ts
{
  id: 1,
  title: "원칙 이름",
  description: "설명",
  cases: [
    { company: "Google", content: "내용" },
    { company: "Uber", content: "내용" },
    ...
  ]
}
```

## 기술 스택

- React 18 + TypeScript
- Vite
- Framer Motion
- Pretendard (CDN), 토스 블루 `#3182F6` 등 디자인 토큰
