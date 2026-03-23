import { Fragment, useCallback, useMemo, useState, useEffect } from 'react'
import {
  ReactFlow,
  Handle,
  Position,
  useNodesState,
  useEdgesState,
  getBezierPath,
} from '@xyflow/react'
import '@xyflow/react/dist/style.css'
import { useTheme } from '../context/ThemeContext'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import {
  faTicket,
  faRobot,
  faFileContract,
  faComments,
  faShieldHalved,
  faChartLine,
  faUser,
  faUserTie,
  faUserGroup,
  faStore,
  faLock,
  faGlobe,
  faServer,
  faArrowUp,
} from '@fortawesome/free-solid-svg-icons'
import { motion, AnimatePresence } from 'framer-motion'

const capabilities = [
  { id: 'rbac', label: 'Role-Based Access', desc: 'Users see only their data', icon: faLock, color: '#FEC514' },
  { id: 'ccs', label: 'Cross-Cluster Search', desc: 'Query across agencies', icon: faGlobe, color: '#48EFCF' },
  { id: 'multi', label: 'Multi-Tenant', desc: 'Share or isolate instances', icon: faServer, color: '#F04E98' },
]

// ── Mesh edge: draws 3 colored parallel lines with arrows between Elastic sites ──
function MeshEdge({ id, sourceX, sourceY, sourcePosition, targetX, targetY, targetPosition }) {
  const [path] = getBezierPath({
    sourceX,
    sourceY,
    sourcePosition,
    targetX,
    targetY,
    targetPosition,
  })
  const colors = ['#48EFCF', '#F04E98', '#FEC514']
  const offsets = [-2, 0, 2]
  return (
    <g>
      <defs>
        {colors.map((c) => (
          <Fragment key={c}>
            <marker id={`mesh-arrow-end-${id}-${c.replace('#', '')}`} markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto">
              <path d="M0,0 L6,3 L0,6" fill={c} stroke="none" />
            </marker>
            <marker id={`mesh-arrow-start-${id}-${c.replace('#', '')}`} markerWidth="6" markerHeight="6" refX="1" refY="3" orient="auto-start-reverse">
              <path d="M0,0 L6,3 L0,6" fill={c} stroke="none" />
            </marker>
          </Fragment>
        ))}
      </defs>
      {colors.map((c, i) => (
        <path
          key={`${id}-${i}`}
          d={path}
          fill="none"
          stroke={c}
          strokeWidth={1.5}
          transform={`translate(0, ${offsets[i]})`}
          markerStart={`url(#mesh-arrow-start-${id}-${c.replace('#', '')})`}
          markerEnd={`url(#mesh-arrow-end-${id}-${c.replace('#', '')})`}
        />
      ))}
    </g>
  )
}

// ── Site node: Elastic at each site (Data Mesh) — compact ──
function SiteMeshNode({ data }) {
  const { label, accentColor, isDark, hasLeft, hasRight } = data
  return (
    <>
      <Handle type="source" position={Position.Bottom} className="!w-2 !h-2 !border-2 !bg-transparent" style={{ borderColor: accentColor }} />
      {hasLeft && <Handle type="target" position={Position.Left} id="left" className="!w-2 !h-2 !border-2 !bg-transparent !opacity-0" />}
      {hasRight && <Handle type="source" position={Position.Right} id="right" className="!w-2 !h-2 !border-2 !bg-transparent !opacity-0" />}
      <div className="flex flex-col items-center">
        <img src="/logo-elastic-glyph-color.png" alt="Elastic" className="w-12 h-12 md:w-14 md:h-14 object-contain" />
        <motion.div className="my-1" initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.2 }}>
          <FontAwesomeIcon icon={faArrowUp} className="text-xs" style={{ color: accentColor }} />
        </motion.div>
        <div className="w-14 h-8 md:w-16 md:h-9 relative" style={{ transform: 'perspective(120px) rotateX(35deg)' }}>
          <div className="absolute inset-0 grid grid-cols-4 gap-0.5">
            {Array.from({ length: 16 }).map((_, i) => (
              <div key={i} className="w-full h-1.5 md:h-2 border rounded-sm" style={{ borderColor: `${accentColor}60`, backgroundColor: `${accentColor}20` }} />
            ))}
          </div>
        </div>
        <span className={`mt-[3px] mb-[5px] text-[8px] md:text-[9px] font-medium ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>{label}</span>
      </div>
    </>
  )
}

function AnalystAccessNode({ data }) {
  const { icon, color, isDark } = data
  return (
    <>
      <Handle type="source" position={Position.Right} className="!w-2 !h-2 !border-2 !bg-transparent" />
      <div
        className={`w-8 h-8 md:w-9 md:h-9 rounded-full flex items-center justify-center border-2 shrink-0 ${
          isDark ? 'bg-white/[0.04]' : 'bg-white'
        }`}
        style={{ borderColor: color }}
      >
        <FontAwesomeIcon icon={icon} className="text-sm md:text-base" style={{ color }} />
      </div>
    </>
  )
}

function SatelliteNode({ data }) {
  const { label, icon, color, isDark, hasTarget } = data
  return (
    <>
      {hasTarget && <Handle type="target" position={Position.Left} id="left" className="!w-2 !h-2 !border-2 !bg-transparent !opacity-0" />}
      <div className="flex flex-col items-center">
        <div
          className={`w-6 h-6 md:w-7 md:h-7 rounded-full flex items-center justify-center border ${
            isDark ? 'bg-white/[0.04]' : 'bg-white'
          }`}
          style={{ borderColor: `${color}60` }}
        >
          <FontAwesomeIcon icon={icon} className="text-[10px] md:text-xs" style={{ color }} />
        </div>
        <span className={`text-[8px] md:text-[9px] font-medium mt-0.5 text-center leading-tight whitespace-pre-line ${
          isDark ? 'text-white/50' : 'text-elastic-dev-blue/50'
        }`}>
          {label}
        </span>
      </div>
    </>
  )
}

function AppNode({ data }) {
  const { label, icon, color, isDark } = data
  return (
    <>
      <Handle type="target" position={Position.Top} className="!w-2 !h-2 !border-2 !bg-transparent" style={{ borderColor: color }} />
      <Handle type="source" position={Position.Bottom} className="!w-2 !h-2 !border-2 !bg-transparent" />
      <div className="flex items-center gap-1.5">
        <div
          className={`w-6 h-6 md:w-7 md:h-7 rounded-full flex items-center justify-center border shrink-0 ${
            isDark ? 'bg-white/[0.04]' : 'bg-white'
          }`}
          style={{ borderColor: color }}
        >
          <FontAwesomeIcon icon={icon} className="text-[10px] md:text-xs" style={{ color }} />
        </div>
        <span className={`text-[9px] md:text-[10px] font-semibold ${isDark ? 'text-white/90' : 'text-elastic-dev-blue/90'}`}>
          {label}
        </span>
      </div>
    </>
  )
}

function UserNode({ data }) {
  const { label, icon, color, isDark } = data
  return (
    <>
      <Handle type="target" position={Position.Top} className="!w-2 !h-2 !border-2 !bg-transparent" style={{ borderColor: `${color}60` }} />
      <div className="flex items-center gap-1.5">
        <div
          className={`w-6 h-6 md:w-7 md:h-7 rounded-full flex items-center justify-center border shrink-0 ${
            isDark ? 'bg-white/[0.04]' : 'bg-white'
          }`}
          style={{ borderColor: `${color}60` }}
        >
          <FontAwesomeIcon icon={icon} className="text-[10px] md:text-xs" style={{ color }} />
        </div>
        <span className={`text-[9px] md:text-[10px] font-semibold whitespace-nowrap ${isDark ? 'text-white/80' : 'text-elastic-dev-blue/80'}`}>
          {label}
        </span>
      </div>
    </>
  )
}

const nodeTypes = {
  siteMesh: SiteMeshNode,
  satellite: SatelliteNode,
  analystAccess: AnalystAccessNode,
  app: AppNode,
  user: UserNode,
}

// ── Arc edge: curves up and around observability, then down to security's left edge ──
function ArcAroundEdge({ id, sourceX, sourceY, targetX, targetY, style }) {
  // Cubic bezier: c1 pulls curve up/right (peak over observability), c2 brings it down to security's left
  const c1x = sourceX + 55
  const c1y = sourceY - 65
  const c2x = targetX - 20
  const c2y = targetY - 35
  const path = `M ${sourceX} ${sourceY} C ${c1x} ${c1y} ${c2x} ${c2y} ${targetX} ${targetY}`
  return <path id={id} d={path} fill="none" stroke={style?.stroke} strokeWidth={style?.strokeWidth ?? 1.5} />
}

const edgeTypes = {
  mesh: MeshEdge,
  arcAround: ArcAroundEdge,
}

function createInitialNodes(isDark) {
  const common = { isDark }
  // Row 1: Data Mesh — Site 1, Site 2, Site N (Elastic at each) + satellites
  // Row 2: App layer (connects from Elastic layer)
  // Row 3: User layer
  return [
    // Analyst Access (icon, left) → connects to Observability & Security
    { id: 'analystAccess', type: 'analystAccess', position: { x: 20, y: -35 }, data: { ...common, icon: faUserTie, color: '#48EFCF' } },
    // Above Site 1: Observability & Logging, Security (receive from Analyst Access)
    { id: 'observability', type: 'satellite', position: { x: 100, y: -35 }, data: { ...common, label: 'Observability\n& Logging', icon: faChartLine, color: '#48EFCF', hasTarget: true } },
    { id: 'security', type: 'satellite', position: { x: 165, y: -35 }, data: { ...common, label: 'Security', icon: faShieldHalved, color: '#FF957D', hasTarget: true } },
    // Row 1: Multi-site Elastic (Data Mesh)
    { id: 'site1', type: 'siteMesh', position: { x: 100, y: 10 }, data: { ...common, label: 'ITS', accentColor: '#48EFCF', hasLeft: true, hasRight: true } },
    { id: 'site2', type: 'siteMesh', position: { x: 320, y: 10 }, data: { ...common, label: 'Office of State Comptroller', accentColor: '#F04E98', hasLeft: true, hasRight: true } },
    { id: 'site3', type: 'siteMesh', position: { x: 540, y: 10 }, data: { ...common, label: 'Division of Budget', accentColor: '#FEC514', hasLeft: true, hasRight: false } },
    // Row 2: App layer
    { id: 'ticketing', type: 'app', position: { x: 80, y: 200 }, data: { ...common, label: 'Ticketing', icon: faTicket, color: '#0B64DD' } },
    { id: 'chatbot', type: 'app', position: { x: 250, y: 200 }, data: { ...common, label: 'Public Chatbot', icon: faRobot, color: '#48EFCF' } },
    { id: 'contracts', type: 'app', position: { x: 400, y: 200 }, data: { ...common, label: 'Contracts', icon: faFileContract, color: '#F04E98' } },
    { id: 'procurement', type: 'app', position: { x: 560, y: 200 }, data: { ...common, label: 'Procurement', icon: faComments, color: '#FEC514' } },
    // Row 3: User layer
    { id: 'agency', type: 'user', position: { x: 120, y: 300 }, data: { ...common, label: 'Agency Staff', icon: faUserGroup, color: '#0B64DD' } },
    { id: 'citizens', type: 'user', position: { x: 280, y: 300 }, data: { ...common, label: 'Citizens', icon: faUser, color: '#48EFCF' } },
    { id: 'vendors', type: 'user', position: { x: 440, y: 300 }, data: { ...common, label: 'Vendors', icon: faStore, color: '#F04E98' } },
  ]
}

function createInitialEdges(isDark) {
  const strokeColor = isDark ? 'rgba(255,255,255,0.85)' : 'rgba(0,0,0,0.5)'
  return [
    // Analyst Access → Observability & Security (white)
    { id: 'analyst-obs', source: 'analystAccess', target: 'observability', targetHandle: 'left', type: 'default', style: { stroke: strokeColor, strokeWidth: 1.5 } },
    { id: 'analyst-sec', source: 'analystAccess', target: 'security', targetHandle: 'left', type: 'arcAround', style: { stroke: strokeColor, strokeWidth: 1.5 } },
    // Mesh: Elastic cluster connections — colored (teal, pink, yellow) with arrows
    { id: 'mesh-1-2', source: 'site1', target: 'site2', type: 'mesh', sourceHandle: 'right', targetHandle: 'left' },
    { id: 'mesh-2-3', source: 'site2', target: 'site3', type: 'mesh', sourceHandle: 'right', targetHandle: 'left' },
    // Elastic layer → App layer — white
    { id: 'e-ticketing', source: 'site1', target: 'ticketing', type: 'default', style: { stroke: strokeColor, strokeWidth: 2 } },
    { id: 'e-ticketing-2', source: 'site2', target: 'ticketing', type: 'default', style: { stroke: strokeColor, strokeWidth: 2 } },
    { id: 'e-chatbot', source: 'site1', target: 'chatbot', type: 'default', style: { stroke: strokeColor, strokeWidth: 2 } },
    { id: 'e-contracts', source: 'site3', target: 'contracts', type: 'default', style: { stroke: strokeColor, strokeWidth: 2 } },
    { id: 'e-contracts-2', source: 'site2', target: 'contracts', type: 'default', style: { stroke: strokeColor, strokeWidth: 2 } },
    { id: 'e-procurement', source: 'site3', target: 'procurement', type: 'default', style: { stroke: strokeColor, strokeWidth: 2 } },
    // App → User — curved
    { id: 't-agency', source: 'ticketing', target: 'agency', type: 'default', style: { stroke: strokeColor, strokeWidth: 2 } },
    { id: 'c-agency', source: 'chatbot', target: 'agency', type: 'default', style: { stroke: strokeColor, strokeWidth: 2 } },
    { id: 'c-citizens', source: 'chatbot', target: 'citizens', type: 'default', style: { stroke: strokeColor, strokeWidth: 2 } },
    { id: 'p-vendors', source: 'contracts', target: 'vendors', type: 'default', style: { stroke: strokeColor, strokeWidth: 2 } },
    { id: 'pr-vendors', source: 'procurement', target: 'vendors', type: 'default', style: { stroke: strokeColor, strokeWidth: 2 } },
  ]
}

function ODSArchitectureMeshScene() {
  const { theme } = useTheme()
  const isDark = theme === 'dark'
  const [activeCapability, setActiveCapability] = useState(null)

  const initialNodes = useMemo(() => createInitialNodes(isDark), [isDark])
  const initialEdges = useMemo(() => createInitialEdges(isDark), [isDark])

  const [nodes, setNodes, onNodesChange] = useNodesState(initialNodes)
  const [edges, setEdges, onEdgesChange] = useEdgesState(initialEdges)

  // Update node data when theme changes
  useEffect(() => {
    setNodes(createInitialNodes(isDark))
    setEdges(createInitialEdges(isDark))
  }, [isDark, setNodes, setEdges])

  const onInit = useCallback(({ fitView }) => {
    fitView({ padding: 0.2, duration: 400 })
  }, [])

  return (
    <div className="scene !py-2 !px-2 flex flex-col h-full min-h-screen">
      <div className="flex-1 flex flex-col w-full max-w-[100%] min-h-0">
        {/* Compact header */}
        <motion.div
          className="text-center mb-2 shrink-0"
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <span className={`text-eyebrow text-xs md:text-sm ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`}>
            Architecture
          </span>
          <h2 className={`text-headline text-2xl md:text-3xl font-extrabold mt-0.5 ${isDark ? 'text-white' : 'text-elastic-dark-ink'}`}>
            Operational Data Store <span className="gradient-text">with Elastic</span>
          </h2>
          <p className={`text-sm mt-1 ${isDark ? 'text-white/50' : 'text-elastic-dev-blue/50'}`}>
            Query globally, store locally — Cross-Cluster Search connects sites
          </p>
        </motion.div>

        {/* React Flow diagram — full screen, blue background */}
        <div
          className="flex-1 min-h-0 rounded-xl overflow-hidden border w-full relative"
          style={{
            width: '100%',
            minHeight: 400,
            borderColor: isDark ? 'rgba(255,255,255,0.1)' : 'rgba(0,0,0,0.08)',
            background: isDark
              ? '#101C3F'
              : 'linear-gradient(135deg, rgba(255,255,255,0.6), rgba(255,255,255,0.95))',
          }}
        >
          <ReactFlow
            className="ods-flow"
            nodes={nodes}
            edges={edges}
            onNodesChange={onNodesChange}
            onEdgesChange={onEdgesChange}
            onInit={onInit}
            nodeTypes={nodeTypes}
            edgeTypes={edgeTypes}
            nodesDraggable={false}
            nodesConnectable={false}
            elementsSelectable={false}
            panOnDrag={false}
            zoomOnScroll={false}
            zoomOnPinch={false}
            zoomOnDoubleClick={false}
            preventScrolling={false}
            proOptions={{ hideAttribution: true }}
            defaultEdgeOptions={{
              type: 'smoothstep',
              markerEnd: undefined,
              markerStart: undefined,
            }}
          />
        </div>

        {/* Capabilities bar */}
        <motion.div
          className="flex items-center justify-center gap-3 mt-2 flex-wrap shrink-0"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.9 }}
        >
          {capabilities.map((cap) => (
            <button
              key={cap.id}
              onClick={() => setActiveCapability(activeCapability === cap.id ? null : cap.id)}
              className={`flex items-center gap-2 px-4 py-2.5 rounded-xl border-2 transition-all ${
                activeCapability === cap.id
                  ? isDark
                    ? 'bg-white/[0.06] border-white/30'
                    : 'bg-white border-elastic-dev-blue/30'
                  : isDark
                    ? 'bg-white/[0.02] border-white/8 hover:border-white/20'
                    : 'bg-white/50 border-black/5 hover:border-elastic-dev-blue/20'
              }`}
            >
              <div
                className={`w-8 h-8 rounded-lg flex items-center justify-center ${isDark ? 'bg-white/10' : 'bg-elastic-dev-blue/10'}`}
              >
                <FontAwesomeIcon icon={cap.icon} className={`text-sm ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`} />
              </div>
              <div className="text-left">
                <span className={`text-sm font-semibold block leading-tight ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                  {cap.label}
                </span>
                <span className={`text-[10px] ${isDark ? 'text-white/40' : 'text-elastic-dev-blue/40'}`}>
                  {cap.desc}
                </span>
              </div>
            </button>
          ))}
        </motion.div>

        {/* Active capability detail */}
        <AnimatePresence>
          {activeCapability && (
            <motion.div
              className={`mt-3 p-3 rounded-xl border text-center max-w-3xl mx-auto ${
                isDark ? 'bg-white/[0.02] border-white/10' : 'bg-white/70 border-elastic-dev-blue/10'
              }`}
              initial={{ opacity: 0, y: 10, height: 0 }}
              animate={{ opacity: 1, y: 0, height: 'auto' }}
              exit={{ opacity: 0, y: 10, height: 0 }}
            >
              {activeCapability === 'rbac' && (
                <p className={`text-sm ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
                  <span className="font-semibold">Document-level security</span> and
                  field-level restrictions ensure each agency sees only their authorized data within the shared platform.
                </p>
              )}
              {activeCapability === 'ccs' && (
                <p className={`text-sm ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
                  <span className="font-semibold">Cross-cluster search</span> lets
                  analysts query data across independent Elastic deployments without moving or copying data.
                </p>
              )}
              {activeCapability === 'multi' && (
                <p className={`text-sm ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
                  Smaller agencies <span className="font-semibold">share a single instance</span> with
                  namespace isolation, while larger agencies get dedicated deployments — all searchable as one.
                </p>
              )}
            </motion.div>
          )}
        </AnimatePresence>
      </div>
    </div>
  )
}

export default ODSArchitectureMeshScene
