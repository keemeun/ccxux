import { useState } from 'react'
import { Sidebar } from './components/Sidebar'
import { MainContent } from './components/MainContent'
import type { ContentKey } from './types'
import styles from './App.module.css'

export default function App() {
  const [selectedKey, setSelectedKey] = useState<ContentKey | null>('purpose')

  return (
    <div className={styles.app}>
      <header className={styles.header}>
        <h1 className={styles.pageTitle}>UX 공통 원칙</h1>
        <p className={styles.pageDesc}>
        AI를 활용해 정리한 공통 UX 패턴 원칙 초안
        </p>
      </header>

      <div className={styles.layout}>
        <aside className={styles.aside}>
          <Sidebar selectedKey={selectedKey} onSelect={setSelectedKey} />
        </aside>
        <main className={styles.main}>
          <MainContent selectedKey={selectedKey} />
        </main>
      </div>
    </div>
  )
}
