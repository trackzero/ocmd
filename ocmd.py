import os
import sys
import json
import openai

STATE_FILE = '/tmp/ocmd_state.json'


def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, 'r') as f:
            return json.load(f)
    return {'messages': []}


def save_state(state):
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == 'reset':
        save_state({'messages': []})
        print('Context reset.')
        return

    question = ' '.join(sys.argv[1:])
    if not question:
        print('Provide a question.')
        return

    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print('OPENAI_API_KEY not found.')
        return

    client = openai.OpenAI(api_key=api_key)

    state = load_state()
    state['messages'].append({'role': 'user', 'content': question})
    response = client.chat.completions.create(
        model='gpt-3.5-turbo',
        messages=state['messages']
    )
    answer = response.choices[0].message.content.strip()
    state['messages'].append({'role': 'assistant', 'content': answer})
    save_state(state)
    print(answer)


if __name__ == '__main__':
    main()
