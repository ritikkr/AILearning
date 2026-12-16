### Learning
https://excalidraw.com/#json=oYxujpWrXxGo-NZ0_aeDO,DoXlRnQ85LtXGSAEENW3Cw

### Important Notes
Vectors is just like a numerical representation of text in numbers. so that you can apply techniques like similarity search, cosine similarity . similar kind of result can be retried from the vector database.

Every LLM model have a fixed size for context while embedding the input, so we can put all 100 pages to the context.
Different model may have different context size but its limited. so that's why we divide our data into different chunk adn then we put them into vectors store 
and we fetch only similar data based on search operation.

![alt text](image-11.png)



![alt text](image.png)

![alt text](image-1.png)

![alt text](image-2.png)

![alt text](image-3.png)

![alt text](image-4.png)

![alt text](image-5.png)

![alt text](image-6.png)

![alt text](image-7.png)

![alt text](image-8.png)

![alt text](image-10.png)
![alt text](<Screenshot 2025-11-28 at 4.00.46 AM.png>)
![alt text](image-13.png)

<img width="1766" height="632" alt="image" src="https://github.com/user-attachments/assets/51e37a8b-15eb-495f-8e05-2b969e3ecc1a" />

Reinforcement Learning with human feedback (RLHF)

https://www.trychroma.com/?gad_source=1&gad_campaignid=23211005173&gbraid=0AAAABBrV6L9l_6mg1DyJMQ6sAbknqN5U1&gclid=CjwKCAiA86_JBhAIEiwA4i9JuzJiusurYZizpHGZ2-nQI3KIOtT0mypk7QIAq-JXwPDhjoVZqwTnTRoCKfkQAvD_BwE

![alt text](image-9.png)



## Project Description
My project aims to leverage Large Language Models (LLMs) and vector databases to efficiently store and retrieve large amounts of text data. The goal is to enable fast and accurate search functionality within the constraints of limited context sizes.

## Python Project setup with virtual env

1. create folder
2. uv init
3. uv venv
4. .venv\Scripts\Activate
5. create requirements.txt ( add dependencies)
6. uv add -r requirements.txt


## Document data structure langchain
https://reference.langchain.com/python/langchain_core/documents/

Document loader converts the document data into langchain document structure

![alt text](image-12.png)

