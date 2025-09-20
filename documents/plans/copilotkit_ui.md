# DeepAgents CopilotKit UI Implementation Plan

## 📋 Project Overview

This document outlines the comprehensive plan for implementing a modern, interactive web UI for the DeepAgents project using CopilotKit. The goal is to transform DeepAgents from a command-line research tool into a visual, collaborative research platform that leverages CopilotKit's latest features for LangGraph integration.

### 🎯 Vision
Create a **visual research assistant** where users can:
- Watch AI agents work in real-time with live progress updates
- Manage research artifacts (files, todos, notes) through an intuitive interface
- Collaborate with multiple AI subagents simultaneously
- Approve/reject tool calls with human oversight
- See research progress and agent delegation patterns visually

### 🔍 Key Features to Implement
- **Real-time Chat Interface** with streaming responses
- **Virtual File System Browser** for managing research files
- **Todo Management System** with progress tracking
- **Subagent Status Dashboard** showing active agents and their tasks
- **Human-in-the-Loop Approval Flows** for tool execution
- **Research Progress Visualization** with timeline and status indicators
- **Multi-agent Collaboration View** showing agent interactions
- **Export/Import Capabilities** for research sessions

---

## 🏗️ Architecture Design

### **Technical Stack**

#### Backend
- **FastAPI** - High-performance async web framework
- **CopilotKit Runtime** - LangGraph agent orchestration
- **DeepAgents** - Core research agent functionality
- **Pydantic** - Data validation and serialization
- **Uvicorn** - ASGI server for production deployment

#### Frontend
- **Next.js 15** - React framework with App Router
- **CopilotKit React Components** - Pre-built UI components
- **Tailwind CSS** - Utility-first CSS framework
- **shadcn/ui** - Modern component library
- **React Hook Form** - Form state management
- **Zustand** - Lightweight state management

#### Communication
- **GraphQL** - Real-time data communication (CopilotKit)
- **WebSockets** - Live agent status updates
- **Server-Sent Events** - Streaming responses

### **System Architecture**

```mermaid
graph TB
    subgraph "Frontend (Next.js)"
        UI["React UI Components"]
        CKC["CopilotKit React Components"]
        State["Zustand Store"]
        API["GraphQL Client"]
    end

    subgraph "Backend (FastAPI)"
        Routes["FastAPI Routes"]
        CKR["CopilotKit Runtime"]
        DA["DeepAgents Graph"]
        DB["State Management"]
    end

    subgraph "External Services"
        LLM["LLM Providers"]
        Storage["File Storage"]
    end

    UI --> API
    CKC --> API
    API --> CKR
    CKR --> DA
    DA --> DB
    DA --> LLM
    DA --> Storage
```

---

## 🔧 Backend Implementation Plan

### **Phase 1: FastAPI Server Setup**

#### 1.1 Project Structure
```
deepagents-ui/
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI application
│   │   ├── routers/
│   │   │   ├── agents.py          # Agent management endpoints
│   │   │   ├── files.py           # File system endpoints
│   │   │   └── todos.py           # Todo management endpoints
│   │   ├── models/
│   │   │   ├── agent.py           # Agent models
│   │   │   ├── file.py            # File models
│   │   │   └── todo.py            # Todo models
│   │   └── services/
│   │       ├── agent_service.py   # Agent orchestration
│   │       ├── file_service.py    # File operations
│   │       └── todo_service.py    # Todo management
│   └── requirements.txt
└── frontend/
    └── (Next.js structure)
```

#### 1.2 FastAPI Application Setup
```python
# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from copilotkit.integrations.fastapi import add_fastapi_endpoint

from .services.agent_service import get_deepagents_graph
from .routers import agents, files, todos

app = FastAPI(title="DeepAgents UI")

# CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(agents.router)
app.include_router(files.router)
app.include_router(todos.router)

# CopilotKit endpoint
deepagents_graph = get_deepagents_graph()
add_fastapi_endpoint(app, deepagents_graph, "/copilotkit")

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

#### 1.3 DeepAgents Integration
```python
# app/services/agent_service.py
from typing import Optional
from deepagents import create_deep_agent, SubAgent, async_create_deep_agent
from copilotkit import LangGraphAgent, CopilotKitRemoteEndpoint
from langchain_openai import ChatOpenAI

def get_deepagents_graph():
    """Create and configure DeepAgents graph with CopilotKit integration"""

    # Define subagents
    research_subagent = SubAgent(
        name="research-agent",
        description="Conducts in-depth research on specific topics",
        prompt="""You are a dedicated research specialist...
        Your final answer should be comprehensive and well-structured.""",
        tools=["internet_search"]  # Will be defined in main app
    )

    critique_subagent = SubAgent(
        name="critique-agent",
        description="Critiques and improves research reports",
        prompt="""You are an expert editor and critic...
        Focus on structure, depth, and clarity."""
    )

    # Create main agent with CopilotKit integration
    graph = create_deep_agent(
        tools=[internet_search],  # Will be defined
        instructions="""You are an expert research coordinator...
        Use subagents strategically for deep research tasks.""",
        subagents=[research_subagent, critique_subagent],
        builtin_tools=["write_todos", "write_file", "read_file", "edit_file"]
    )

    # Wrap with CopilotKit
    return LangGraphAgent(
        name="deepagents-research",
        description="Advanced research agent with subagent coordination",
        graph=graph,
        langgraph_config={
            "streaming": True,
            "callbacks": True
        }
    )
```

### **Phase 2: CopilotKit Runtime Configuration**

#### 2.1 Custom State Management
```python
# Custom state merger for DeepAgents
def merge_deepagent_state(state: dict, messages: List[BaseMessage], actions: List[Any], agent_name: str):
    """Custom state merger that handles todos and files"""
    updated_state = state.copy()

    # Handle todos
    if "todos" in state:
        # Merge todo lists intelligently
        updated_state["todos"] = merge_todos(state["todos"], actions)

    # Handle files
    if "files" in state:
        # Merge file changes
        updated_state["files"] = merge_files(state["files"], actions)

    return updated_state

# Custom message converter
def convert_messages_for_deepagents(messages: List[Message]) -> List[BaseMessage]:
    """Convert CopilotKit messages to LangChain format with DeepAgents context"""
    converted = []
    for msg in messages:
        if msg.type == "human":
            converted.append(HumanMessage(content=msg.content))
        elif msg.type == "ai":
            converted.append(AIMessage(content=msg.content))
        # Handle tool messages and custom DeepAgents messages
    return converted
```

#### 2.2 Enhanced Configuration
```python
# Custom CopilotKit configuration for DeepAgents
copilotkit_config = CopilotKitConfig(
    merge_state=merge_deepagent_state,
    convert_messages=convert_messages_for_deepagents,
    emit_messages=True,                    # Show AI messages
    emit_tool_calls=True,                  # Show tool execution
    emit_intermediate_state=True          # Show progress updates
)

# Configure LangGraph execution
langgraph_config = {
    "recursion_limit": 100,
    "streaming": True,
    "callbacks": [
        # Custom callback for file operations
        DeepAgentsFileCallback(),
        # Custom callback for todo management
        DeepAgentsTodoCallback()
    ]
}
```

### **Phase 3: API Endpoints**

#### 3.1 REST Endpoints for UI State
```python
# app/routers/files.py
from fastapi import APIRouter, HTTPException
from typing import Dict, List
from pydantic import BaseModel

router = APIRouter(prefix="/api/files", tags=["files"])

class FileInfo(BaseModel):
    name: str
    content: str
    size: int
    last_modified: str

@router.get("/", response_model=Dict[str, FileInfo])
async def get_files():
    """Get all files in the virtual filesystem"""
    # Implementation to retrieve files from DeepAgents state
    pass

@router.post("/{filename}")
async def create_file(filename: str, content: str):
    """Create a new file in the virtual filesystem"""
    # Implementation
    pass

@router.get("/{filename}")
async def get_file(filename: str):
    """Get a specific file"""
    # Implementation
    pass

# Similar endpoints for todos and agents
```

#### 3.2 WebSocket Endpoints for Real-time Updates
```python
from fastapi import WebSocket
import json
from typing import Dict, Any

@app.websocket("/ws/agent-status")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            # Send real-time agent status updates
            status_data = await get_agent_status()
            await websocket.send_text(json.dumps(status_data))
    except:
        await websocket.close()
```

---

## 🎨 Frontend Implementation Plan

### **Phase 1: Next.js Project Setup**

#### 1.1 Project Structure
```
frontend/
├── app/
│   ├── layout.tsx                 # Root layout with CopilotKit provider
│   ├── page.tsx                   # Main dashboard
│   ├── api/
│   │   └── copilotkit/            # CopilotKit API routes
│   ├── research/
│   │   └── page.tsx               # Research interface
│   └── components/
│       ├── ui/                    # Reusable UI components
│       ├── agents/                # Agent-specific components
│       ├── files/                 # File management components
│       └── todos/                 # Todo management components
├── lib/
│   ├── copilotkit.ts             # CopilotKit configuration
│   ├── api.ts                    # API client functions
│   └── stores/                   # State management
└── package.json
```

#### 1.2 CopilotKit Provider Setup
```typescript
// app/layout.tsx
import { CopilotKitProvider } from "@copilotkit/react-core";
import { CopilotKitCSS } from "@copilotkit/react-ui";

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>
        <CopilotKitProvider
          url="/api/copilotkit"
          headers={{
            "Authorization": `Bearer ${process.env.NEXT_PUBLIC_API_KEY}`
          }}
        >
          <CopilotKitCSS />
          {children}
        </CopilotKitProvider>
      </body>
    </html>
  );
}
```

#### 1.3 API Routes for CopilotKit
```typescript
// app/api/copilotkit/route.ts
import { POST } from "@copilotkit/runtime-client-gql";

export async function POST(request: Request) {
  // Proxy requests to FastAPI backend
  const response = await fetch("http://localhost:8000/copilotkit", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(await request.json()),
  });

  return response;
}
```

### **Phase 2: Core UI Components**

#### 2.1 Chat Interface Component
```typescript
// app/components/ChatInterface.tsx
"use client";

import { useCopilotChat } from "@copilotkit/react-core";
import { CopilotChat } from "@copilotkit/react-ui";

export function ChatInterface() {
  const {
    messages,
    appendMessage,
    isLoading,
    visibleMessages
  } = useCopilotChat();

  return (
    <div className="flex flex-col h-full">
      <CopilotChat
        messages={visibleMessages}
        onSubmitMessage={appendMessage}
        isLoading={isLoading}
        className="flex-1"
      />
    </div>
  );
}
```

#### 2.2 File Browser Component
```typescript
// app/components/files/FileBrowser.tsx
"use client";

import { useState, useEffect } from "react";
import { FileIcon, FolderIcon } from "lucide-react";

interface FileInfo {
  name: string;
  content: string;
  size: number;
  last_modified: string;
}

export function FileBrowser() {
  const [files, setFiles] = useState<Record<string, FileInfo>>({});
  const [selectedFile, setSelectedFile] = useState<string | null>(null);

  useEffect(() => {
    fetchFiles();
  }, []);

  const fetchFiles = async () => {
    try {
      const response = await fetch("/api/files");
      const data = await response.json();
      setFiles(data);
    } catch (error) {
      console.error("Failed to fetch files:", error);
    }
  };

  return (
    <div className="border rounded-lg p-4">
      <h3 className="text-lg font-semibold mb-4">Research Files</h3>
      <div className="space-y-2">
        {Object.entries(files).map(([filename, file]) => (
          <div
            key={filename}
            className={`flex items-center p-2 rounded cursor-pointer hover:bg-gray-100 ${
              selectedFile === filename ? "bg-blue-100" : ""
            }`}
            onClick={() => setSelectedFile(filename)}
          >
            <FileIcon className="w-4 h-4 mr-2" />
            <span className="flex-1">{filename}</span>
            <span className="text-sm text-gray-500">
              {file.size} bytes
            </span>
          </div>
        ))}
      </div>

      {selectedFile && (
        <FileViewer
          filename={selectedFile}
          content={files[selectedFile]?.content || ""}
        />
      )}
    </div>
  );
}
```

#### 2.3 Todo Manager Component
```typescript
// app/components/todos/TodoManager.tsx
"use client";

import { useState, useEffect } from "react";
import { CheckCircle, Circle, Plus } from "lucide-react";

interface Todo {
  content: string;
  status: "pending" | "in_progress" | "completed";
}

export function TodoManager() {
  const [todos, setTodos] = useState<Todo[]>([]);
  const [newTodo, setNewTodo] = useState("");

  const addTodo = () => {
    if (newTodo.trim()) {
      setTodos([...todos, { content: newTodo, status: "pending" }]);
      setNewTodo("");
    }
  };

  const updateTodoStatus = (index: number, status: Todo["status"]) => {
    const updated = [...todos];
    updated[index].status = status;
    setTodos(updated);
  };

  return (
    <div className="border rounded-lg p-4">
      <h3 className="text-lg font-semibold mb-4">Research Tasks</h3>

      <div className="flex gap-2 mb-4">
        <input
          type="text"
          value={newTodo}
          onChange={(e) => setNewTodo(e.target.value)}
          placeholder="Add a research task..."
          className="flex-1 px-3 py-2 border rounded"
          onKeyPress={(e) => e.key === "Enter" && addTodo()}
        />
        <button
          onClick={addTodo}
          className="px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600"
        >
          <Plus className="w-4 h-4" />
        </button>
      </div>

      <div className="space-y-2">
        {todos.map((todo, index) => (
          <div key={index} className="flex items-center gap-3 p-2 rounded hover:bg-gray-50">
            <button
              onClick={() => updateTodoStatus(
                index,
                todo.status === "completed" ? "pending" : "completed"
              )}
              className="text-gray-500 hover:text-green-600"
            >
              {todo.status === "completed" ?
                <CheckCircle className="w-5 h-5" /> :
                <Circle className="w-5 h-5" />
              }
            </button>
            <span className={todo.status === "completed" ? "line-through text-gray-500" : ""}>
              {todo.content}
            </span>
          </div>
        ))}
      </div>
    </div>
  );
}
```

#### 2.4 Agent Status Dashboard
```typescript
// app/components/agents/AgentDashboard.tsx
"use client";

import { useState, useEffect } from "react";
import { Bot, Activity, Clock } from "lucide-react";

interface AgentStatus {
  name: string;
  status: "idle" | "working" | "waiting" | "completed";
  current_task?: string;
  progress?: number;
}

export function AgentDashboard() {
  const [agents, setAgents] = useState<AgentStatus[]>([]);

  useEffect(() => {
    // Fetch initial agent status
    fetchAgentStatus();

    // Set up real-time updates via WebSocket
    const ws = new WebSocket("ws://localhost:8000/ws/agent-status");
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      setAgents(data.agents);
    };

    return () => ws.close();
  }, []);

  const fetchAgentStatus = async () => {
    try {
      const response = await fetch("/api/agents/status");
      const data = await response.json();
      setAgents(data);
    } catch (error) {
      console.error("Failed to fetch agent status:", error);
    }
  };

  const getStatusColor = (status: AgentStatus["status"]) => {
    switch (status) {
      case "idle": return "text-gray-500";
      case "working": return "text-blue-500";
      case "waiting": return "text-yellow-500";
      case "completed": return "text-green-500";
      default: return "text-gray-500";
    }
  };

  const getStatusIcon = (status: AgentStatus["status"]) => {
    switch (status) {
      case "working": return <Activity className="w-4 h-4 animate-pulse" />;
      case "waiting": return <Clock className="w-4 h-4" />;
      case "completed": return <CheckCircle className="w-4 h-4" />;
      default: return <Bot className="w-4 h-4" />;
    }
  };

  return (
    <div className="border rounded-lg p-4">
      <h3 className="text-lg font-semibold mb-4">Agent Status</h3>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {agents.map((agent) => (
          <div key={agent.name} className="border rounded p-3">
            <div className="flex items-center justify-between mb-2">
              <h4 className="font-medium">{agent.name}</h4>
              <div className={`flex items-center gap-1 ${getStatusColor(agent.status)}`}>
                {getStatusIcon(agent.status)}
                <span className="text-sm capitalize">{agent.status}</span>
              </div>
            </div>

            {agent.current_task && (
              <p className="text-sm text-gray-600 mb-2">{agent.current_task}</p>
            )}

            {agent.progress !== undefined && (
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div
                  className="bg-blue-500 h-2 rounded-full transition-all duration-300"
                  style={{ width: `${agent.progress}%` }}
                />
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
```

### **Phase 3: Main Dashboard Layout**

#### 3.1 Dashboard Layout Component
```typescript
// app/components/Dashboard.tsx
"use client";

import { useState } from "react";
import { ChatInterface } from "./ChatInterface";
import { FileBrowser } from "./files/FileBrowser";
import { TodoManager } from "./todos/TodoManager";
import { AgentDashboard } from "./agents/AgentDashboard";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";

export function Dashboard() {
  const [activeTab, setActiveTab] = useState("chat");

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-white border-b p-4">
        <div className="max-w-7xl mx-auto flex items-center justify-between">
          <h1 className="text-2xl font-bold text-gray-900">DeepAgents Research Platform</h1>
          <div className="flex items-center gap-4">
            <span className="text-sm text-gray-500">Real-time collaboration with AI agents</span>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto p-6">
        <Tabs value={activeTab} onValueChange={setActiveTab} className="w-full">
          <TabsList className="grid w-full grid-cols-4">
            <TabsTrigger value="chat">Chat</TabsTrigger>
            <TabsTrigger value="files">Files</TabsTrigger>
            <TabsTrigger value="todos">Tasks</TabsTrigger>
            <TabsTrigger value="agents">Agents</TabsTrigger>
          </TabsList>

          <TabsContent value="chat" className="mt-6">
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
              <div className="lg:col-span-2">
                <ChatInterface />
              </div>
              <div className="space-y-6">
                <AgentDashboard />
              </div>
            </div>
          </TabsContent>

          <TabsContent value="files" className="mt-6">
            <FileBrowser />
          </TabsContent>

          <TabsContent value="todos" className="mt-6">
            <TodoManager />
          </TabsContent>

          <TabsContent value="agents" className="mt-6">
            <AgentDashboard />
          </TabsContent>
        </Tabs>
      </main>
    </div>
  );
}
```

### **Phase 4: Human-in-the-Loop Integration**

#### 4.1 Tool Approval Component
```typescript
// app/components/approval/ToolApproval.tsx
"use client";

import { useState } from "react";
import { Check, X, Edit } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

interface ToolCall {
  id: string;
  name: string;
  args: Record<string, any>;
  description?: string;
}

interface ToolApprovalProps {
  toolCall: ToolCall;
  onApprove: (toolCall: ToolCall) => void;
  onReject: (toolCall: ToolCall) => void;
  onEdit: (toolCall: ToolCall, newArgs: Record<string, any>) => void;
}

export function ToolApproval({ toolCall, onApprove, onReject, onEdit }: ToolApprovalProps) {
  const [isEditing, setIsEditing] = useState(false);
  const [editedArgs, setEditedArgs] = useState(toolCall.args);

  const handleApprove = () => {
    onApprove(toolCall);
  };

  const handleReject = () => {
    onReject(toolCall);
  };

  const handleEdit = () => {
    onEdit(toolCall, editedArgs);
  };

  return (
    <Card className="border-amber-200 bg-amber-50">
      <CardHeader>
        <CardTitle className="flex items-center gap-2">
          <span className="text-amber-600">🔧</span>
          Tool Execution Request
        </CardTitle>
      </CardHeader>
      <CardContent>
        <div className="space-y-4">
          <div>
            <h4 className="font-medium">Tool: {toolCall.name}</h4>
            {toolCall.description && (
              <p className="text-sm text-gray-600 mt-1">{toolCall.description}</p>
            )}
          </div>

          <div>
            <h4 className="font-medium mb-2">Arguments:</h4>
            <pre className="bg-gray-100 p-3 rounded text-sm overflow-x-auto">
              {JSON.stringify(toolCall.args, null, 2)}
            </pre>
          </div>

          <div className="flex gap-2">
            <Button onClick={handleApprove} className="bg-green-500 hover:bg-green-600">
              <Check className="w-4 h-4 mr-1" />
              Approve
            </Button>

            <Button
              variant="outline"
              onClick={() => setIsEditing(!isEditing)}
              className="border-blue-500 text-blue-600 hover:bg-blue-50"
            >
              <Edit className="w-4 h-4 mr-1" />
              Edit
            </Button>

            <Button onClick={handleReject} variant="destructive">
              <X className="w-4 h-4 mr-1" />
              Reject
            </Button>
          </div>

          {isEditing && (
            <div className="border-t pt-4">
              <h4 className="font-medium mb-2">Edit Arguments:</h4>
              <textarea
                value={JSON.stringify(editedArgs, null, 2)}
                onChange={(e) => {
                  try {
                    setEditedArgs(JSON.parse(e.target.value));
                  } catch (error) {
                    // Invalid JSON, keep previous value
                  }
                }}
                className="w-full h-32 p-3 border rounded font-mono text-sm"
                placeholder="Edit tool arguments as JSON..."
              />
              <Button onClick={handleEdit} className="mt-2">
                Apply Changes
              </Button>
            </div>
          )}
        </div>
      </CardContent>
    </Card>
  );
}
```

#### 4.2 Approval Flow Integration
```typescript
// app/components/approval/ApprovalManager.tsx
"use client";

import { useCopilotAction } from "@copilotkit/react-core";
import { ToolApproval } from "./ToolApproval";

export function ApprovalManager() {
  const [pendingApprovals, setPendingApprovals] = useState<ToolCall[]>([]);

  useCopilotAction({
    name: "request_tool_approval",
    description: "Request approval for tool execution",
    parameters: [
      {
        name: "tool_call",
        type: "object",
        description: "The tool call requiring approval"
      }
    ],
    render: ({ args, respond }) => {
      const toolCall = args.tool_call as ToolCall;

      const handleApprove = () => {
        setPendingApprovals(prev => prev.filter(t => t.id !== toolCall.id));
        respond({ approved: true });
      };

      const handleReject = () => {
        setPendingApprovals(prev => prev.filter(t => t.id !== toolCall.id));
        respond({ approved: false });
      };

      const handleEdit = (editedToolCall: ToolCall, newArgs: Record<string, any>) => {
        setPendingApprovals(prev => prev.filter(t => t.id !== toolCall.id));
        respond({ approved: true, edited_args: newArgs });
      };

      return (
        <ToolApproval
          toolCall={toolCall}
          onApprove={handleApprove}
          onReject={handleReject}
          onEdit={handleEdit}
        />
      );
    }
  });

  return (
    <div className="fixed bottom-4 right-4 z-50">
      {pendingApprovals.length > 0 && (
        <div className="bg-white border rounded-lg shadow-lg p-4">
          <p className="text-sm text-gray-600">
            {pendingApprovals.length} tool{pendingApprovals.length > 1 ? 's' : ''} awaiting approval
          </p>
        </div>
      )}
    </div>
  );
}
```

---

## 📊 State Management Architecture

### **Frontend State Management**

#### Zustand Store Structure
```typescript
// lib/stores/deepagents-store.ts
import { create } from "zustand";

interface DeepAgentState {
  // Agent state
  agents: AgentStatus[];
  currentAgent: string | null;

  // File state
  files: Record<string, FileInfo>;
  selectedFile: string | null;

  // Todo state
  todos: Todo[];
  completedTodos: Todo[];

  // UI state
  activeTab: string;
  isLoading: boolean;
  error: string | null;

  // Actions
  setAgents: (agents: AgentStatus[]) => void;
  setFiles: (files: Record<string, FileInfo>) => void;
  setTodos: (todos: Todo[]) => void;
  setActiveTab: (tab: string) => void;
  setLoading: (loading: boolean) => void;
  setError: (error: string | null) => void;
}

export const useDeepAgentStore = create<DeepAgentState>((set) => ({
  agents: [],
  currentAgent: null,
  files: {},
  selectedFile: null,
  todos: [],
  completedTodos: [],
  activeTab: "chat",
  isLoading: false,
  error: null,

  setAgents: (agents) => set({ agents }),
  setFiles: (files) => set({ files }),
  setTodos: (todos) => set({ todos }),
  setActiveTab: (activeTab) => set({ activeTab }),
  setLoading: (isLoading) => set({ isLoading }),
  setError: (error) => set({ error }),
}));
```

#### Custom Hooks for DeepAgents Features
```typescript
// lib/hooks/use-deepagents.ts
import { useCopilotChat } from "@copilotkit/react-core";
import { useDeepAgentStore } from "../stores/deepagents-store";

export function useDeepAgents() {
  const { messages, appendMessage, isLoading } = useCopilotChat();
  const {
    agents,
    files,
    todos,
    setAgents,
    setFiles,
    setTodos,
    setLoading,
    setError
  } = useDeepAgentStore();

  // Fetch initial state from backend
  const initializeState = async () => {
    try {
      const [agentsRes, filesRes, todosRes] = await Promise.all([
        fetch("/api/agents/status"),
        fetch("/api/files"),
        fetch("/api/todos")
      ]);

      const [agents, files, todos] = await Promise.all([
        agentsRes.json(),
        filesRes.json(),
        todosRes.json()
      ]);

      setAgents(agents);
      setFiles(files);
      setTodos(todos);
    } catch (error) {
      setError("Failed to initialize state");
    }
  };

  // Enhanced message handling with state updates
  const sendMessage = async (content: string) => {
    setLoading(true);
    try {
      await appendMessage({ content, role: "user" });

      // State will be updated automatically via WebSocket
      // and CopilotKit message streaming
    } catch (error) {
      setError("Failed to send message");
    } finally {
      setLoading(false);
    }
  };

  return {
    messages,
    agents,
    files,
    todos,
    isLoading,
    sendMessage,
    initializeState
  };
}
```

### **Backend State Management**

#### DeepAgents State Integration
```python
# Custom state schema for DeepAgents UI
class DeepAgentUIState(BaseModel):
    """Extended state schema for UI integration"""
    todos: List[Todo] = []
    files: Dict[str, str] = {}
    agents: List[AgentStatus] = []
    ui_metadata: Dict[str, Any] = {}

# Custom state merger for UI updates
def merge_ui_state(
    state: DeepAgentUIState,
    messages: List[BaseMessage],
    actions: List[Any],
    agent_name: str
) -> DeepAgentUIState:
    """Merge UI-relevant state changes"""

    # Extract todo operations from tool calls
    todo_operations = extract_todo_operations(actions)
    if todo_operations:
        state.todos = apply_todo_operations(state.todos, todo_operations)

    # Extract file operations from tool calls
    file_operations = extract_file_operations(actions)
    if file_operations:
        state.files = apply_file_operations(state.files, file_operations)

    # Update agent status based on current operations
    state.agents = update_agent_status(state.agents, actions, agent_name)

    return state
```

---

## 🗓️ Development Roadmap

### **Phase 1: Foundation (Weeks 1-2)**
- [ ] Set up FastAPI backend with CopilotKit integration
- [ ] Create Next.js frontend with basic layout
- [ ] Implement GraphQL API proxy
- [ ] Set up state management with Zustand
- [ ] Create basic chat interface
- [ ] Deploy to development environment

### **Phase 2: Core Features (Weeks 3-4)**
- [ ] Implement file browser component
- [ ] Create todo management system
- [ ] Build agent status dashboard
- [ ] Add real-time WebSocket updates
- [ ] Integrate human-in-the-loop approval flows
- [ ] Add error handling and loading states

### **Phase 3: Advanced Features (Weeks 5-6)**
- [ ] Implement streaming responses
- [ ] Add research progress visualization
- [ ] Create multi-agent collaboration view
- [ ] Build export/import functionality
- [ ] Add search and filtering capabilities
- [ ] Implement responsive design

### **Phase 4: Polish and Testing (Weeks 7-8)**
- [ ] Performance optimization
- [ ] Comprehensive testing (unit, integration, E2E)
- [ ] Accessibility improvements
- [ ] Documentation and user guides
- [ ] Security audit and hardening
- [ ] Production deployment

---

## 🧪 Testing Strategy

### **Unit Testing**
```typescript
// tests/components/ChatInterface.test.tsx
import { render, screen, fireEvent } from "@testing-library/react";
import { ChatInterface } from "../../components/ChatInterface";

describe("ChatInterface", () => {
  it("renders chat messages correctly", () => {
    render(<ChatInterface />);

    expect(screen.getByText("Send a message")).toBeInTheDocument();
  });

  it("handles message submission", async () => {
    render(<ChatInterface />);

    const input = screen.getByPlaceholderText("Type your message...");
    const button = screen.getByText("Send");

    fireEvent.change(input, { target: { value: "Test message" } });
    fireEvent.click(button);

    expect(screen.getByText("Test message")).toBeInTheDocument();
  });
});
```

### **Integration Testing**
```python
# tests/test_api_integration.py
import pytest
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture
def client():
    return TestClient(app)

def test_chat_endpoint(client):
    response = client.post("/copilotkit", json={
        "messages": [{"role": "user", "content": "Test question"}]
    })
    assert response.status_code == 200
    assert "messages" in response.json()

def test_file_operations(client):
    # Test file creation
    response = client.post("/api/files/test.txt", json={
        "content": "Test content"
    })
    assert response.status_code == 200

    # Test file retrieval
    response = client.get("/api/files/test.txt")
    assert response.status_code == 200
    assert response.json()["content"] == "Test content"
```

### **End-to-End Testing**
```typescript
// tests/e2e/deepagents.spec.ts
import { test, expect } from "@playwright/test";

test.describe("DeepAgents UI", () => {
  test("complete research workflow", async ({ page }) => {
    await page.goto("/");

    // Send a research question
    await page.fill("[data-testid='chat-input']", "What is LangGraph?");
    await page.click("[data-testid='send-button']");

    // Verify response
    await expect(page.locator("[data-testid='chat-message']")).toBeVisible();

    // Check if todos were created
    await page.click("[data-testid='todos-tab']");
    await expect(page.locator("[data-testid='todo-item']")).toHaveCount(1);

    // Verify file creation
    await page.click("[data-testid='files-tab']");
    await expect(page.locator("[data-testid='file-item']")).toBeVisible();
  });
});
```

---

## 🚀 Deployment and Production

### **Container Setup**
```dockerfile
# Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install Python dependencies
COPY backend/requirements.txt .
RUN pip install -r requirements.txt

# Copy application code
COPY backend/app ./app

# Install Node.js for frontend
RUN curl -fsSL https://deb.nodesource.com/setup_18.x | bash -
RUN apt-get install -y nodejs

# Copy and build frontend
COPY frontend ./frontend
WORKDIR /app/frontend
RUN npm ci && npm run build

WORKDIR /app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### **Environment Configuration**
```yaml
# docker-compose.yml
version: "3.8"
services:
  deepagents-ui:
    build: .
    ports:
      - "8000:8000"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - DATABASE_URL=${DATABASE_URL}
    volumes:
      - ./data:/app/data
    restart: unless-stopped

  # Optional: Redis for session management
  redis:
    image: redis:alpine
    ports:
      - "6379:6379"
```

### **Monitoring and Observability**
```python
# app/monitoring.py
from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

def setup_monitoring(app: FastAPI):
    Instrumentator().instrument(app).expose(app, include_in_schema=False)

    # Add custom metrics
    from prometheus_client import Counter, Histogram
    chat_requests = Counter("chat_requests_total", "Total chat requests")
    response_time = Histogram("chat_response_time", "Chat response time")

    return chat_requests, response_time
```

---

## 📈 Success Metrics

### **Technical Metrics**
- [ ] API response time < 200ms for chat
- [ ] WebSocket connection success rate > 99%
- [ ] File upload/download success rate > 95%
- [ ] Human-in-the-loop approval completion rate > 90%

### **User Experience Metrics**
- [ ] Task completion rate (research questions answered)
- [ ] User engagement (time spent in app)
- [ ] Feature adoption (usage of different tools)
- [ ] Error rate (failed operations)

### **Performance Metrics**
- [ ] Memory usage < 512MB per session
- [ ] CPU usage < 30% average
- [ ] Concurrent user capacity > 100
- [ ] Uptime > 99.9%

---

## 🎉 Conclusion

This implementation plan provides a comprehensive roadmap for transforming DeepAgents into a modern, interactive research platform using CopilotKit. The plan balances technical feasibility with user experience, ensuring that researchers get a powerful yet intuitive tool for deep research tasks.

The modular architecture allows for incremental development and testing, while the integration with CopilotKit's latest features ensures access to cutting-edge AI agent capabilities. The result will be a platform that makes deep research more accessible, collaborative, and efficient.

**Next Steps:**
1. Begin Phase 1 implementation (Foundation)
2. Set up development environment
3. Create initial prototypes
4. Gather user feedback for iterative improvements

This plan positions DeepAgents as a leading AI-powered research platform that bridges the gap between command-line tools and modern web applications.