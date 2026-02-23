import { forwardRef } from 'react'
import { CompanyTabs } from './CompanyTabs'
import type { Principle } from '../types'
import styles from './PrincipleSection.module.css'

interface PrincipleSectionProps {
  principle: Principle
}

export const PrincipleSection = forwardRef<HTMLElement, PrincipleSectionProps>(
  function PrincipleSection({ principle }, ref) {
    return (
      <section
        ref={ref}
        id={`principle-${principle.id}`}
        className={styles.section}
      >
        <h2 className={styles.title}>{principle.title}</h2>
        <p className={styles.description}>{principle.description}</p>
        {principle.cases.length > 0 && (
          <div className={styles.casesBlock}>
            <h3 className={styles.casesTitle}>기업별 적용 사례</h3>
            <CompanyTabs cases={principle.cases} sectionId={principle.id} />
          </div>
        )}
      </section>
    )
  }
)
