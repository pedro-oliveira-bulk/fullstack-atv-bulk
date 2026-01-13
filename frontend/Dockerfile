FROM node:17-alpine

WORKDIR /app
COPY package*.json /app/

RUN npm install --silent
RUN npm install -g react-scripts@5.0.0

RUN apk add --no-cache curl

COPY . ./

CMD ["npm", "start"]
