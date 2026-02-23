import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// GitHub Pages: 저장소 이름에 맞게 변경하세요. (예: repo 이름이 'toss-dsr-ui'면 '/toss-dsr-ui/')
const repoName = 'toss-dsr-ui'

export default defineConfig({
  plugins: [react()],
  base: `/${repoName}/`,
})
