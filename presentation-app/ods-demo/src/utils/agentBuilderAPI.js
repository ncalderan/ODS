/**
 * Agent Builder API utilities for querying agents.
 */

const KIBANA_URL = import.meta.env.VITE_KIBANA_URL || 'https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com'
const API_KEY = import.meta.env.VITE_ELASTIC_API_KEY || ''

/**
 * Query an Agent Builder agent.
 * @param {string} question - User's question
 * @param {string} agentId - Agent ID to query
 * @returns {Promise<{response: string, responseTime: number}>}
 */
export async function queryAgent(question, agentId) {
  const startTime = Date.now()
  
  try {
    const response = await fetch(`${KIBANA_URL}/api/agent_builder/converse`, {
      method: 'POST',
      headers: {
        'Authorization': `ApiKey ${API_KEY}`,
        'Content-Type': 'application/json',
        'kbn-xsrf': 'true'
      },
      body: JSON.stringify({
        input: question,
        agent_id: agentId
      })
    })
    
    const responseTime = ((Date.now() - startTime) / 1000).toFixed(2)
    
    if (!response.ok) {
      const errorText = await response.text()
      throw new Error(`API error (${response.status}): ${errorText}`)
    }
    
    const result = await response.json()
    
    return {
      response: result.response || result.message || 'No response received',
      responseTime: parseFloat(responseTime),
      citations: result.citations || [],
      toolCalls: result.tool_calls || []
    }
  } catch (error) {
    const responseTime = ((Date.now() - startTime) / 1000).toFixed(2)
    throw {
      message: error.message,
      responseTime: parseFloat(responseTime)
    }
  }
}

/**
 * Test agent performance with multiple questions.
 * @param {string[]} questions - Array of test questions
 * @param {string} agentId - Agent ID to test
 * @returns {Promise<Array<{question: string, success: boolean, time: number, error?: string}>>}
 */
export async function testAgentPerformance(questions, agentId) {
  const results = []
  
  for (const question of questions) {
    try {
      const result = await queryAgent(question, agentId)
      results.push({
        question,
        success: true,
        time: result.responseTime,
        responseLength: result.response.length
      })
    } catch (error) {
      results.push({
        question,
        success: false,
        time: error.responseTime || 0,
        error: error.message
      })
    }
  }
  
  return results
}
