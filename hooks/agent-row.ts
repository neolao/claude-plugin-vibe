import type { Register } from 'claude-code'

const RESET = '\x1b[0m'

const ICONS: Record<string, string> = {
  completed: '\x1b[32m✓' + RESET,
  failed: '\x1b[31m✗' + RESET,
  killed: '\x1b[31m✗' + RESET,
  running: '\x1b[33m▶' + RESET,
}
const OTHER_ICON = '\x1b[2m○' + RESET

export const register: Register = on => {
  on('ui.render', { component: 'AgentRow' }, ($, e, next) => {
    const agent = e.props
    let icon = ICONS[agent.taskStatus]
    if (icon === undefined) {
      icon = OTHER_ICON
    }
    const name = agent.name ?? agent.type
    const description = agent.description.replace(/\n/g, ' ')
    const body = `${icon} \x1b[1m${name}${RESET} — ${description} · ${agent.tokenCount} tok`

    return next({ ...e, props: { ...e.props, body } })
  })
}
